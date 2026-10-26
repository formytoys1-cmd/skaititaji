#!/usr/bin/env python
"""Мост «инбокс → GitHub Issues».

Читает боевой инбокс через защищённый agent-API и создаёт GitHub Issue на
каждое сообщение модератора, требующее внимания (последнее слово в треде за
модератором, тред активен). Идемпотентно: в тело каждого Issue вшивается
маркер `inbox-thread-<tid>-msg-<msgid>`; повторный запуск не создаёт дублей.

Так сообщения из веб-консоли становятся задачами в GitHub, которые можно
назначить на GitHub Copilot coding agent (автономные PR) — полностью без
запущенной локальной сессии агента.

Окружение:
  SKAIT_BASE_URL   базовый URL (по умолчанию https://skaititaji.onrender.com)
  AGENT_API_KEY    ключ агента (репо-секрет)
  GH_TOKEN         токен для gh CLI (в Actions — secrets.GITHUB_TOKEN)
  DRY_RUN          "1" — только печать, без создания Issue (для локального теста)
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

import httpx

BASE_URL = os.getenv("SKAIT_BASE_URL", "https://skaititaji.onrender.com").rstrip("/")
API_KEY = os.getenv("AGENT_API_KEY", "")
DRY_RUN = os.getenv("DRY_RUN", "0") == "1"
LABEL = "inbox"
CLOSED = {"done", "rejected"}
MARKER_RE = re.compile(r"inbox-thread-(\d+)-msg-(\d+)")

# Авто-назначение созданных Issue на облачный GitHub Copilot coding agent.
# Включается автоматически, КОГДА агент доступен на репо (фича включена в
# настройках Copilot). Если назначение не удалось, workflow завершится ошибкой.
# Режим только очереди (без исполнителя): ASSIGN_COPILOT=0.
REPO = os.getenv("GITHUB_REPOSITORY", "formytoys1-cmd/skaititaji")
ASSIGN_COPILOT = os.getenv("ASSIGN_COPILOT", "1") == "1"
# Возможные логины бота coding agent в suggestedActors.
_COPILOT_LOGINS = {"copilot-swe-agent", "Copilot", "copilot"}
_copilot_actor_id: str | None = None
_copilot_checked = False


def _headers() -> dict:
    return {"X-Agent-Key": API_KEY}


def fetch_awaiting() -> list[dict]:
    """Треды, где последнее слово за модератором и тред активен, с деталями."""
    with httpx.Client(base_url=BASE_URL, timeout=30) as c:
        r = c.get("/agent/api/threads", headers=_headers())
        r.raise_for_status()
        awaiting = [
            t for t in r.json().get("threads", [])
            if t.get("last_author") == "moderator" and t.get("status") not in CLOSED
        ]
        details = []
        for t in awaiting:
            d = c.get(f"/agent/api/threads/{t['id']}", headers=_headers())
            d.raise_for_status()
            details.append(d.json())
        return details


def gh(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=check)


def _graphql(query: str) -> dict:
    res = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}"],
        capture_output=True, text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"gh graphql: {res.stderr.strip()}")
    try:
        data = json.loads(res.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError("gh graphql returned invalid JSON") from exc
    if data.get("errors"):
        raise RuntimeError(f"gh graphql: {data['errors']}")
    return data


def copilot_actor_id() -> str | None:
    """ID бота Copilot coding agent, если он назначаемый на этом репо (иначе None).

    Кэшируется на процесс. Это же и проверка «включена ли фича»: пока агент не
    активирован в настройках Copilot, бот не появляется в suggestedActors.
    """
    global _copilot_actor_id, _copilot_checked
    if _copilot_checked:
        return _copilot_actor_id
    _copilot_checked = True
    try:
        owner, name = REPO.split("/", 1)
    except ValueError:
        return None
    q = (
        f'query {{ repository(owner:"{owner}", name:"{name}") {{ '
        f'suggestedActors(capabilities:[CAN_BE_ASSIGNED], first:50) {{ '
        f'nodes {{ login __typename ... on Bot {{ id }} }} }} }} }}'
    )
    data = _graphql(q)
    nodes = (
        data.get("data", {}).get("repository", {})
        .get("suggestedActors", {}).get("nodes", []) or []
    )
    for n in nodes:
        if n.get("login") in _COPILOT_LOGINS and n.get("id"):
            _copilot_actor_id = n["id"]
            break
    return _copilot_actor_id


def _issue_node_id(number: int) -> str | None:
    owner, name = REPO.split("/", 1)
    q = (
        f'query {{ repository(owner:"{owner}", name:"{name}") {{ '
        f'issue(number:{number}) {{ id }} }} }}'
    )
    data = _graphql(q)
    if not data:
        return None
    return data.get("data", {}).get("repository", {}).get("issue", {}).get("id")


def assign_to_copilot(issue_url: str) -> bool:
    """Назначает Issue на Copilot coding agent. Возвращает True при успехе.

    False означает, что исполнитель не назначен, а не успешную обработку.
    """
    actor_id = copilot_actor_id()
    if not actor_id:
        return False
    m = re.search(r"/issues/(\d+)", issue_url or "")
    if not m:
        return False
    node_id = _issue_node_id(int(m.group(1)))
    if not node_id:
        return False
    mutation = (
        f'mutation {{ addAssigneesToAssignable(input:{{'
        f'assignableId:"{node_id}", assigneeIds:["{actor_id}"]}}) {{ '
        f'assignable {{ ... on Issue {{ number }} }} }} }}'
    )
    data = _graphql(mutation)
    return bool(data and "errors" not in data)


def ensure_label() -> None:
    gh("label", "create", LABEL, "--color", "0E8A16",
       "--description", "Ziņa no atgriezeniskās saites konsoles", "--force")


def existing_issues() -> dict[str, dict]:
    """Сохраняет состояние назначения, чтобы повторить неудачный handoff."""
    res = gh("issue", "list", "--label", LABEL, "--state", "all",
             "--limit", "200", "--json", "body,url,state,assignees", check=False)
    if res.returncode != 0:
        raise RuntimeError(f"gh issue list: {res.stderr.strip()}")
    try:
        items = json.loads(res.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError("gh issue list returned invalid JSON") from exc
    found: dict[str, dict] = {}
    for it in items:
        for m in MARKER_RE.finditer(it.get("body") or ""):
            found[m.group(0)] = it
    return found


def last_moderator_msg(detail: dict) -> dict | None:
    mods = [m for m in detail.get("messages", []) if m.get("author") == "moderator"]
    return mods[-1] if mods else None


def create_issue(detail: dict) -> str | None:
    thread = detail["thread"]
    tid = thread["id"]
    msg = last_moderator_msg(detail)
    if not msg:
        return None
    marker = f"inbox-thread-{tid}-msg-{msg['id']}"
    title = f"📨 Inbox #{tid}: {thread.get('title') or 'ziņa'}"[:120]
    atts = detail.get("attachments", [])
    att_lines = "\n".join(
        f"- {a['filename']} ({a.get('content_type') or '?'}, {a.get('size', 0)} B)"
        for a in atts
    ) or "—"
    body = (
        f"**Ziņa no moderatora** (konsole `/admin/inbox`, tēma #{tid}):\n\n"
        f"> {(msg.get('body') or '').strip().replace(chr(10), chr(10)+'> ')}\n\n"
        f"**Pielikumi:** \n{att_lines}\n\n"
        f"**Statuss:** {thread.get('status')} · **Prioritāte:** {thread.get('priority')}\n"
        f"**Konsole:** {BASE_URL}/admin/inbox/{tid}\n\n"
        f"<sub>Automātiski izveidots no atgriezeniskās saites. "
        f"Marķieris: {marker}</sub>\n"
        f"<!-- {marker} -->"
    )
    if DRY_RUN:
        print(f"[dry-run] создал бы Issue: {title}\n  marker={marker}")
        return marker
    ensure_label()
    res = gh("issue", "create", "--title", title, "--body", body,
             "--label", LABEL, check=False)
    if res.returncode != 0:
        print(f"[error] gh issue create: {res.stderr.strip()}", file=sys.stderr)
        return None
    issue_url = res.stdout.strip()
    print(f"[ok] Issue создан: {issue_url}  ({marker})")
    return issue_url


def main() -> int:
    if not API_KEY:
        print("AGENT_API_KEY not set", file=sys.stderr)
        return 2
    try:
        details = fetch_awaiting()
    except (httpx.HTTPError, ValueError) as e:
        print(f"[error] чтение инбокса не удалось: {e}", file=sys.stderr)
        return 1

    if not details:
        print("[inbox-to-issues] новых сообщений модератора нет.")
        return 0

    try:
        present = {} if DRY_RUN else existing_issues()
    except RuntimeError as exc:
        print(f"[error] {exc}", file=sys.stderr)
        return 1
    created = 0
    failures = 0
    for d in details:
        tid = d["thread"]["id"]
        msg = last_moderator_msg(d)
        if not msg:
            continue
        marker = f"inbox-thread-{tid}-msg-{msg['id']}"
        issue = present.get(marker)
        if issue:
            if issue.get("state") == "CLOSED":
                print(f"[skip] закрытое Issue для {marker}")
                continue
            issue_url = issue["url"]
            assigned = any(
                a.get("login") in _COPILOT_LOGINS for a in issue.get("assignees", [])
            )
        else:
            try:
                issue_url = create_issue(d)
            except subprocess.CalledProcessError as exc:
                print(f"[error] gh: {exc.stderr}", file=sys.stderr)
                issue_url = None
            if not issue_url:
                failures += 1
                continue
            created += 1
            assigned = False
        if DRY_RUN:
            continue
        if not ASSIGN_COPILOT:
            print(f"[queue-only] {issue_url}: исполнитель автоматически не запускается.")
            continue
        if not assigned:
            try:
                assigned = assign_to_copilot(issue_url)
            except RuntimeError as exc:
                print(f"[error] назначение {issue_url}: {exc}", file=sys.stderr)
            if not assigned:
                print(f"[error] {issue_url}: задача сохранена, но Copilot не назначен. "
                      "Проверьте доступность coding agent и права токена.",
                      file=sys.stderr)
                failures += 1
                continue
        print(f"[ok] Copilot назначен: {issue_url}; выполнение ещё требует проверки.")
    print(f"[inbox-to-issues] создано Issue: {created}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
