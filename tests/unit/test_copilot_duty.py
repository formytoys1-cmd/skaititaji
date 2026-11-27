import os

from tools import copilot_duty as duty


def t(tid, messages):
    return {"id": tid, "messages": messages, "status": "new", "last_author": "moderator"}


def test_failed_run_retries_only_up_to_limit():
    state = {}
    for _ in range(2):
        todo, exhausted, state = duty.plan([t(4, 5)], state, max_attempts=2)
        assert [x["id"] for x in todo] == [4]
        assert exhausted == []
    todo, exhausted, state = duty.plan([t(4, 5)], state, max_attempts=2)
    assert todo == []
    assert [x["id"] for x in exhausted] == [4]


def test_new_moderator_message_resets_attempts_and_answered_threads_are_pruned():
    state = {"4:5": 2, "3:9": 1}
    todo, exhausted, state = duty.plan([t(4, 6)], state, max_attempts=2)
    assert [x["id"] for x in todo] == [4]
    assert exhausted == []
    assert state == {"4:6": 1}


def test_presence_file_marks_live_agent_only_while_fresh(tmp_path):
    presence = tmp_path / "agent_presence"
    assert not duty.live_agent_online(presence, ttl=90)
    presence.touch()
    os.utime(presence, (1000, 1000))
    assert duty.live_agent_online(presence, ttl=90, now=1060)
    assert not duty.live_agent_online(presence, ttl=90, now=1100)
