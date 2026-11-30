"""Tests for YOUR session prep endpoint (routers/session_prep.py).

They fail until you implement the TODOs. When they all pass, the feature works.
"""

from datetime import datetime, timedelta, timezone

MOOD = {"mood": 2, "energy": 3, "anxiety": 4, "sleep_hours": 6.5, "note": "Stressful day"}


def test_session_prep_summarizes_the_week(client):
    client.post("/api/moods", json={**MOOD, "mood": 2, "anxiety": 4})
    client.post("/api/moods", json={**MOOD, "mood": 4, "anxiety": 2})
    client.post("/api/journal", json={"title": "Shared", "content": "Talk about work",
                                      "share_with_therapist": True})
    client.post("/api/journal", json={"title": "Private", "content": "Only for me"})

    prep = client.get("/api/session-prep").json()

    assert prep["check_in_count"] == 2
    assert prep["average_mood"] == 3.0
    assert prep["average_anxiety"] == 3.0
    assert [e["title"] for e in prep["shared_journal_entries"]] == ["Shared"]
    assert prep["private_journal_count"] == 1  # private text is never included


def test_session_prep_with_no_data(client):
    prep = client.get("/api/session-prep").json()
    assert prep["check_in_count"] == 0
    assert prep["average_mood"] is None


def test_session_prep_respects_since(client):
    client.post("/api/moods", json=MOOD)
    tomorrow = (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()
    prep = client.get("/api/session-prep", params={"since": tomorrow}).json()
    assert prep["check_in_count"] == 0
