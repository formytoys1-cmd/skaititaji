#!/usr/bin/env bash
# Skaitītāji — дежурный агент 24/7 через GitHub Copilot CLI (headless).
# launchd (deploy_extras/launchd/lv.skaititaji.copilotduty.plist) запускает его каждые 3 мин.
# Открытый VS Code не нужен. Порядок прохода:
#   1. tools/copilot_duty.py дёшево проверяет консоль. Нет запросов — выход, AI-кредиты не тратятся.
#   2. Живой агент в VS Code на смене (свежий data/agent_presence) — выход, без дублей.
#   3. Рабочая копия ветки agent/console синхронизируется с main, затем запускается `copilot -p`.
#   4. Новые коммиты агента пушатся в agent/console, затем запускается automerge (гейты → main → Render).
# DUTY_DRY_RUN=1 — всё, кроме запуска Copilot и push (для проверки обёртки).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
WORK="${DUTY_WORKTREE:-$(dirname "$ROOT")/skaititaji-console-agent}"
BRANCH="agent/console"
REPO="formytoys1-cmd/skaititaji"
LOG="$ROOT/data/copilot_duty.log"
LOCK="$ROOT/data/copilot_duty.lock"
PY="$ROOT/.venv/bin/python"
GH="$(command -v gh || echo /opt/homebrew/bin/gh)"
COPILOT="$(command -v copilot || echo /opt/homebrew/bin/copilot)"
# Собственный Copilot CLI проекта: настройки, вход и история сессий — в data/copilot-home
# (вне git), отдельно от других проектов на этом Mac. Вход один раз:
#   COPILOT_HOME=<проект>/data/copilot-home copilot login --host https://luminor.ghe.com
export COPILOT_HOME="${DUTY_COPILOT_HOME:-$ROOT/data/copilot-home}"
export COPILOT_GH_HOST="${COPILOT_GH_HOST:-luminor.ghe.com}"
# Код — на github.com под formytoys1-cmd; вход gh хранится в data/gh-formytoys (вне git).
export GH_CONFIG_DIR="${DUTY_GH_CONFIG_DIR:-$ROOT/data/gh-formytoys}"
unset GH_TOKEN GITHUB_TOKEN
export SKAIT_BASE_URL="${SKAIT_BASE_URL:-https://skaititaji.onrender.com}"
if [ -z "${AGENT_API_KEY:-}" ]; then
  AGENT_API_KEY="$(cat "$ROOT/data/agent_api_key.txt" 2>/dev/null)"
  export AGENT_API_KEY
fi

mkdir -p "$ROOT/data"
mkdir -p "$COPILOT_HOME" && chmod 700 "$COPILOT_HOME"
log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" >> "$LOG"; }
g() { git -C "$WORK" -c credential.helper= -c "credential.helper=!$GH auth git-credential" "$@"; }

# Проход Copilot может идти дольше интервала — второй экземпляр не запускаем.
if [ -f "$LOCK" ]; then
  age=$(( $(date +%s) - $(stat -f %m "$LOCK" 2>/dev/null || echo 0) ))
  [ "$age" -lt 1800 ] && exit 0
fi
touch "$LOCK"
trap 'rm -f "$LOCK"' EXIT

DECISION="$("$PY" -m tools.copilot_duty 2>>"$LOG")"
ACTION="$(printf '%s' "$DECISION" | "$PY" -c 'import sys,json; print(json.load(sys.stdin).get("action","error"))' 2>/dev/null || echo error)"
case "$ACTION" in
  idle) exit 0 ;;
  skip) log "живой агент на смене — Copilot CLI не нужен"; exit 0 ;;
  run) ;;
  *) log "проверка консоли не удалась: $DECISION"; exit 0 ;;
esac
IDS="$(printf '%s' "$DECISION" | "$PY" -c 'import sys,json; print(" ".join(map(str, json.load(sys.stdin)["threads"])))')"
log "консоль: ждут ответа треды $IDS → готовлю рабочую копию"

if ! git -C "$WORK" rev-parse --git-dir >/dev/null 2>&1; then
  git -C "$ROOT" worktree add "$WORK" "$BRANCH" >>"$LOG" 2>&1 || { log "❌ нет рабочей копии $WORK"; exit 0; }
fi
g fetch -q origin >>"$LOG" 2>&1 || { log "❌ git fetch не удался (вход gh: $GH_CONFIG_DIR)"; exit 0; }
g checkout -q "$BRANCH" >>"$LOG" 2>&1 || { log "❌ checkout $BRANCH не удался"; exit 0; }
if [ -n "$(git -C "$WORK" status --porcelain)" ]; then
  g stash push -q -u -m "duty-autostash $(date '+%F %T')" >>"$LOG" 2>&1
  log "незакоммиченные изменения прошлого прохода убраны в git stash"
fi
if ! g merge -q --ff-only origin/main >>"$LOG" 2>&1 \
   && ! g merge -q --no-edit origin/main >>"$LOG" 2>&1; then
  g merge --abort >/dev/null 2>&1
  log "❌ $BRANCH не сливается с main без конфликта — нужен живой агент"
  exit 0
fi
# Относительный .venv внутри рабочей копии: Copilot CLI не просит доступ к чужим путям.
[ -e "$WORK/.venv" ] || ln -s "$ROOT/.venv" "$WORK/.venv"

PROMPT="Ты — дежурный агент проекта Skaitītāji: сайт подачи показаний счётчиков воды в Латвии (FastAPI + SQLModel + Jinja2), продакшен https://skaititaji.onrender.com. Пользователя рядом нет: в чате ничего не спрашивай, все вопросы задавай в тред консоли.
Рабочая копия: $WORK, ветка $BRANCH (уже синхронизирована с origin/main). Python: .venv/bin/python. Сначала прочитай README.md и docs/QUICK_REFERENCE.md (раздел «Консоль модератора»).
Запросы модератора — треды консоли /admin/inbox. Обработай ТОЛЬКО треды: $IDS. Команды (ключ уже в окружении):
  .venv/bin/python -m tools.agent_remote show <id> — вся переписка; вложения: pull <att_id> <путь>;
  .venv/bin/python -m tools.agent_remote review <id> \"текст\" — ответ и статус «на проверку»;
  .venv/bin/python -m tools.agent_remote ask <id> \"вопрос\" — уточнение у модератора.
Для каждого треда:
1) Прочитай всю переписку и вложения. Отвечай на последнее сообщение модератора с учётом всего треда.
2) Если нужна доработка сайта и задача понятна — внеси изменения в коде этой рабочей копии, добавь или обнови тесты, прогони .venv/bin/python -m pytest -q и .venv/bin/python -m ruff check . и закоммить в $BRANCH (conventional commits, например feat(ui): ...). git push не делай и main не трогай: после тебя обёртка сама отправит ветку и запустит automerge с гейтами (тесты, a11y, PWA) → main → деплой Render. Затем review <id> с описанием: что сделано, какие файлы, что проверить на сайте; изменения появятся примерно через 20 минут, если гейты пройдут.
3) Если запрос — вопрос без изменений кода, ответь по сути через review <id>.
4) Если задача неясна или требует решения владельца (деньги, платные тарифы, удаление данных, секреты, продакшен-БД, DNS, Render) — не делай её, задай конкретный вопрос через ask <id>.
Запреты: не выводи и не коммить секреты (каталог data/, ключи, токены); не меняй Render, базу данных и DNS; не включай платное; не удаляй данные; не делай force-push; не трогай другие треды. Не пиши, что изменение уже на сайте — оно появится только после automerge. Отвечай по-русски, коротко и по делу. В конце выведи краткий отчёт."

if [ "${DUTY_DRY_RUN:-0}" = "1" ]; then
  log "DRY RUN: запустил бы Copilot CLI для тредов $IDS в $WORK"
  exit 0
fi

log "запускаю headless Copilot ($COPILOT_GH_HOST) для тредов $IDS"
OUT="$(mktemp)"
trap 'rm -f "$LOCK" "$OUT"' EXIT
# --name: отдельная сессия в списке чатов; --max-ai-credits: потолок расхода на проход;
# --add-dir: .venv рабочей копии — ссылка на .venv основного проекта, без доступа CLI
#   считает её чужим путём и отклоняет запуск python («no one to approve shell path»);
# --deny-tool: ветку отправляет только обёртка (после гейтов automerge), не агент.
( cd "$WORK" && exec "$COPILOT" -p "$PROMPT" --allow-all-tools --no-ask-user \
    --add-dir="$ROOT/.venv" \
    --deny-tool='shell(git push)' \
    --name "🤖 Дежурный агент Skaitītāji $(date '+%d.%m %H:%M')" \
    --max-ai-credits "${DUTY_MAX_CREDITS:-80}" ) > "$OUT" 2>&1 &
CPID=$!
# Кодовая задача дольше ответа на вопрос — даём до 25 минут.
( sleep "${DUTY_TIMEOUT:-1500}"; kill "$CPID" 2>/dev/null ) &
WPID=$!
wait "$CPID" 2>/dev/null
kill "$WPID" 2>/dev/null
wait "$WPID" 2>/dev/null
cat "$OUT" >> "$LOG"
if grep -q -i -E 'Authentication token found but could not be validated|No authentication information|not authenticated|account was suspended' "$OUT"; then
  log "❌ Copilot CLI не авторизован на $COPILOT_GH_HOST — нужен вход: COPILOT_HOME=$COPILOT_HOME copilot login --host https://$COPILOT_GH_HOST"
  # Неудачный вход не считается попыткой: после входа запросы обработаются заново.
  rm -f "$ROOT/data/copilot_duty_state.json"
  exit 0
fi

AHEAD="$(git -C "$WORK" rev-list --count origin/main..HEAD 2>/dev/null || echo 0)"
if [ "${AHEAD:-0}" -gt 0 ]; then
  if g push -q origin "$BRANCH" >>"$LOG" 2>&1; then
    if "$GH" workflow run automerge.yml -R "$REPO" -f branch="$BRANCH" >>"$LOG" 2>&1; then
      log "✅ $AHEAD коммит(ов) отправлено в $BRANCH, automerge запущен"
    else
      log "⚠️ $BRANCH отправлена, но automerge не запустился (сработает по расписанию)"
    fi
  else
    log "❌ git push $BRANCH не удался — коммиты остались локально в $WORK"
  fi
fi
log "проход завершён"
exit 0
