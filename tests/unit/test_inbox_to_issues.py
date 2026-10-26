import json
import subprocess

import pytest

from tools import inbox_to_issues as bridge


@pytest.fixture()
def inbox(monkeypatch):
    monkeypatch.setattr(bridge, "API_KEY", "test-agent-key")
    monkeypatch.setattr(bridge, "DRY_RUN", False)
    monkeypatch.setattr(bridge, "ASSIGN_COPILOT", True)
    detail = {
        "thread": {"id": 2, "title": "Agent check", "status": "new"},
        "messages": [{"id": 4, "author": "moderator", "body": "Check agent"}],
        "attachments": [],
    }
    monkeypatch.setattr(bridge, "fetch_awaiting", lambda: [detail])
    return "inbox-thread-2-msg-4"


def test_existing_unassigned_issue_retries_handoff(inbox, monkeypatch):
    issue_url = "https://github.com/example/project/issues/29"
    monkeypatch.setattr(bridge, "existing_issues", lambda: {
        inbox: {"url": issue_url, "state": "OPEN", "assignees": []},
    })
    calls = []
    monkeypatch.setattr(bridge, "assign_to_copilot", lambda url: calls.append(url) or True)
    monkeypatch.setattr(bridge, "create_issue", lambda detail: pytest.fail("duplicate issue"))
    assert bridge.main() == 0
    assert calls == [issue_url]


def test_failed_handoff_is_not_green(inbox, monkeypatch, capsys):
    monkeypatch.setattr(bridge, "existing_issues", lambda: {})
    monkeypatch.setattr(bridge, "create_issue", lambda detail: "https://example.com/issues/29")
    monkeypatch.setattr(bridge, "assign_to_copilot", lambda url: False)
    assert bridge.main() == 1
    assert "Copilot не назначен" in capsys.readouterr().err


def test_existing_assigned_issue_is_not_dispatched_twice(inbox, monkeypatch):
    monkeypatch.setattr(bridge, "existing_issues", lambda: {
        inbox: {"url": "https://example.com/issues/29", "state": "OPEN",
                "assignees": [{"login": "copilot-swe-agent"}]},
    })
    monkeypatch.setattr(bridge, "assign_to_copilot", lambda url: pytest.fail("duplicate dispatch"))
    assert bridge.main() == 0


def test_closed_issue_is_not_reopened(inbox, monkeypatch):
    monkeypatch.setattr(bridge, "existing_issues", lambda: {
        inbox: {"url": "https://example.com/issues/29", "state": "CLOSED", "assignees": []},
    })
    monkeypatch.setattr(bridge, "assign_to_copilot", lambda url: pytest.fail("closed issue"))
    assert bridge.main() == 0


def test_queue_only_is_explicit(inbox, monkeypatch, capsys):
    monkeypatch.setattr(bridge, "ASSIGN_COPILOT", False)
    monkeypatch.setattr(bridge, "existing_issues", lambda: {})
    monkeypatch.setattr(bridge, "create_issue", lambda detail: "https://example.com/issues/29")
    monkeypatch.setattr(bridge, "assign_to_copilot", lambda url: pytest.fail("queue-only"))
    assert bridge.main() == 0
    assert "[queue-only]" in capsys.readouterr().out


def test_issue_listing_error_cannot_create_duplicates(inbox, monkeypatch):
    def fail():
        raise RuntimeError("GitHub unavailable")

    monkeypatch.setattr(bridge, "existing_issues", fail)
    monkeypatch.setattr(bridge, "create_issue", lambda detail: pytest.fail("unsafe duplicate"))
    assert bridge.main() == 1


def test_existing_issues_retains_assignment(monkeypatch):
    issue = {"body": "<!-- inbox-thread-2-msg-4 -->", "url": "https://example.com/29",
             "state": "OPEN", "assignees": [{"login": "copilot-swe-agent"}]}
    monkeypatch.setattr(bridge, "gh", lambda *a, **k:
                        subprocess.CompletedProcess(a, 0, json.dumps([issue]), ""))
    assert bridge.existing_issues() == {"inbox-thread-2-msg-4": issue}


def test_graphql_errors_are_surfaced(monkeypatch):
    monkeypatch.setattr(bridge.subprocess, "run", lambda *a, **k:
                        subprocess.CompletedProcess(a, 0, '{"errors":[{"message":"denied"}]}', ""))
    with pytest.raises(RuntimeError, match="denied"):
        bridge._graphql("query")


def test_assignment_adds_agent_without_replacing_human(monkeypatch):
    monkeypatch.setattr(bridge, "copilot_actor_id", lambda: "BOT_ID")
    monkeypatch.setattr(bridge, "_issue_node_id", lambda number: "ISSUE_ID")
    queries = []
    monkeypatch.setattr(bridge, "_graphql", lambda query:
                        queries.append(query) or {"data": {}})
    assert bridge.assign_to_copilot("https://github.com/example/project/issues/29")
    assert "addAssigneesToAssignable" in queries[0]
    assert "replaceActors" not in queries[0]
