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


def test_times_include_timezone(client):
    created = client.post("/api/moods", json=MOOD).json()["created_at"]
    assert created.endswith("Z") or created.endswith("+00:00")
