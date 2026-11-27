#!/usr/bin/env python
"""Решатель дежурного агента (tools/copilot_duty.sh): запускать ли Copilot CLI.

Печатает JSON:
  {"action": "idle"}                    — ждущих запросов нет, Copilot не нужен;
  {"action": "skip", "reason": "live"}  — живой агент в VS Code на смене;
  {"action": "run", "threads": [...]}   — есть запросы, для них запускать Copilot.

Попытки считаются по ключу «тред:число сообщений». Если Copilot упал, не ответив,
тот же запрос повторяется не больше DUTY_MAX_ATTEMPTS раз. Это нужно, чтобы не
расходовать AI-кредиты каждые 3 минуты. Новое сообщение модератора меняет ключ и
сбрасывает счётчик.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import httpx

from tools.agent_watch_live import BASE_URL, PRESENCE_FILE, awaiting_threads

ROOT = Path(__file__).resolve().parent.parent
STATE_FILE = Path(os.getenv("DUTY_STATE_FILE", str(ROOT / "data" / "copilot_duty_state.json")))
MAX_ATTEMPTS = int(os.getenv("DUTY_MAX_ATTEMPTS", "2"))
PRESENCE_TTL = float(os.getenv("DUTY_PRESENCE_TTL", "90"))


def thread_key(thread: dict) -> str:
    return f"{thread['id']}:{thread.get('messages')}"


def live_agent_online(path: Path, ttl: float = PRESENCE_TTL, now: float | None = None) -> bool:
    try:
        age = (now if now is not None else time.time()) - path.stat().st_mtime
    except FileNotFoundError:
        return False
    return age < ttl


def plan(threads: list[dict], state: dict[str, int],
         max_attempts: int = MAX_ATTEMPTS) -> tuple[list[dict], list[dict], dict[str, int]]:
    """Возвращает (к запуску, исчерпанные, новое состояние) и сразу засчитывает попытку."""
    current = {thread_key(t): t for t in threads}
    new_state = {k: v for k, v in state.items() if k in current}
    todo, exhausted = [], []
    for key, thread in current.items():
        if new_state.get(key, 0) >= max_attempts:
            exhausted.append(thread)
            continue
        new_state[key] = new_state.get(key, 0) + 1
        todo.append(thread)
    return todo, exhausted, new_state


def _load_state() -> dict[str, int]:
    try:
        data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _save_state(state: dict[str, int]) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")


def main() -> int:
    if live_agent_online(Path(PRESENCE_FILE)):
        print(json.dumps({"action": "skip", "reason": "live"}))
        return 0
    try:
        with httpx.Client(base_url=BASE_URL) as client:
            threads = awaiting_threads(client)
    except (httpx.HTTPError, ValueError, KeyError) as exc:
        print(json.dumps({"action": "error", "error": str(exc)}, ensure_ascii=False))
        return 1
    todo, exhausted, state = plan(threads, _load_state())
    _save_state(state)
    print(json.dumps({
        "action": "run" if todo else "idle",
        "threads": [t["id"] for t in todo],
        "exhausted": [t["id"] for t in exhausted],
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
