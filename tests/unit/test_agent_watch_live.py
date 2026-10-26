import httpx
import pytest

from tools import agent_watch_live as watch


def client_for(payload, status=200):
    return httpx.Client(
        base_url="https://example.com",
        transport=httpx.MockTransport(lambda request: httpx.Response(status, json=payload)),
    )


def test_watcher_returns_only_awaiting_threads():
    payload = {"threads": [
        {"id": 1, "status": "new", "last_author": "moderator"},
        {"id": 2, "status": "done", "last_author": "moderator"},
        {"id": 3, "status": "in_progress", "last_author": "agent"},
    ]}
    with client_for(payload) as client:
        assert [t["id"] for t in watch.awaiting_threads(client)] == [1]


@pytest.mark.parametrize("payload", [{}, {"threads": None}, {"threads": {}}])
def test_bad_inbox_response_is_not_empty_success(payload):
    with client_for(payload) as client:
        with pytest.raises((KeyError, ValueError)):
            watch.awaiting_threads(client)


def test_invalid_key_fails_without_alive_heartbeat(monkeypatch, capsys):
    client = client_for({"detail": "Invalid agent key"}, status=401)
    monkeypatch.setattr(watch.httpx, "Client", lambda **kwargs: client)
    monkeypatch.setattr(watch, "API_KEY", "test-agent-key")
    assert watch.main() == 1
    assert "жив," not in capsys.readouterr().out


def test_network_failure_timeout_is_not_no_messages(monkeypatch, capsys):
    def network_failure(client):
        raise httpx.ConnectError("Network unavailable")

    monkeypatch.setattr(watch, "awaiting_threads", network_failure)
    monkeypatch.setattr(watch, "API_KEY", "test-agent-key")
    monkeypatch.setattr(watch, "MAX_WAIT", 1)
    clock = iter([0, 2])
    monkeypatch.setattr(watch.time, "time", lambda: next(clock))
    assert watch.main() == 1
    assert "новых сообщений нет" not in capsys.readouterr().out
