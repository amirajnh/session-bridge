from datetime import datetime, timedelta, timezone

MOOD = {"mood": 2, "energy": 3, "anxiety": 4, "sleep_hours": 6.5, "note": "Stressful day"}


def test_health(client):
    assert client.get("/api/health").json() == {"status": "ok"}


def test_crisis_resources_are_always_available(client):
    data = client.get("/api/crisis-resources").json()
    assert any(r["phone"] == "112" for r in data["resources"])


# ---------- Mood check-ins ----------

def test_create_and_list_mood(client):
    response = client.post("/api/moods", json=MOOD)
    assert response.status_code == 201
    assert response.json()["mood"] == 2

    moods = client.get("/api/moods").json()
    assert len(moods) == 1
    assert moods[0]["note"] == "Stressful day"


def test_mood_must_be_between_1_and_5(client):
    assert client.post("/api/moods", json={**MOOD, "mood": 6}).status_code == 422
    assert client.post("/api/moods", json={**MOOD, "anxiety": 0}).status_code == 422


def test_delete_mood(client):
    entry_id = client.post("/api/moods", json=MOOD).json()["id"]
    assert client.delete(f"/api/moods/{entry_id}").status_code == 204
    assert client.get("/api/moods").json() == []
    assert client.delete(f"/api/moods/{entry_id}").status_code == 404


# ---------- Journal ----------

def test_journal_entries_are_private_by_default(client):
    entry = client.post("/api/journal", json={"title": "A thought", "content": "..."}).json()
    assert entry["share_with_therapist"] is False


def test_patient_can_change_sharing(client):
    entry_id = client.post("/api/journal", json={"title": "T", "content": "C"}).json()["id"]
    response = client.patch(f"/api/journal/{entry_id}/share", params={"share": True})
    assert response.json()["share_with_therapist"] is True


def test_empty_journal_entry_is_rejected(client):
    assert client.post("/api/journal", json={"title": "", "content": "x"}).status_code == 422


# ---------- Session prep ----------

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


def test_times_include_timezone(client):
    created = client.post("/api/moods", json=MOOD).json()["created_at"]
    assert created.endswith("Z") or created.endswith("+00:00")
