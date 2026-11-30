"""Tests for YOUR journal endpoints (routers/journal.py).

They fail until you implement the TODOs. When they all pass, the feature works.
"""


def test_journal_entries_are_private_by_default(client):
    entry = client.post("/api/journal", json={"title": "A thought", "content": "..."}).json()
    assert entry["share_with_therapist"] is False


def test_patient_can_change_sharing(client):
    entry_id = client.post("/api/journal", json={"title": "T", "content": "C"}).json()["id"]
    response = client.patch(f"/api/journal/{entry_id}/share", params={"share": True})
    assert response.json()["share_with_therapist"] is True


def test_empty_journal_entry_is_rejected(client):
    assert client.post("/api/journal", json={"title": "", "content": "x"}).status_code == 422
