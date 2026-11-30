# 🌉 SessionBridge

![ci](https://github.com/amirajnh/session-bridge/actions/workflows/ci.yml/badge.svg)

**Bridging the time between therapy sessions.**

Many people in therapy have important thoughts, feelings and symptoms during the week, but by the next session they are forgotten. SessionBridge helps patients **track their mood**, **write down thoughts the moment they happen**, and walk into each session with a **clear overview of their week**.

> 🚧 **Early version (MVP) in active development.** Not for real patient data yet; see *Privacy & safety*.

## ✨ Features
- 🌤️ **Daily check-in:** mood, energy and anxiety on a 1–5 scale, sleep hours and a short note
- 📓 **Journal:** write thoughts down before they disappear. Every entry is **private by default**
- 🔒 **Patient controls sharing:** only entries the patient marks as "shared" appear in the session prep, and they can change their mind any time
- 🗂️ **Session prep:** a summary of the week (averages, hardest day, shared thoughts) that can be printed or saved as PDF
- 🆘 **Crisis help on every page:** emergency number and TelefonSeelsorge are always visible

## 🛠️ Tech stack
| Layer | Technology |
|---|---|
| Frontend | React 19, Vite, plain CSS |
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL (SQLite for quick local start), SQLAlchemy 2.0 |
| Testing / CI | pytest, GitHub Actions |

## 🏗️ Architecture
```
React (Vite, :5173)  ──/api──►  FastAPI (:8000)  ──SQLAlchemy──►  PostgreSQL / SQLite
   Check-in                       /api/moods                         mood_entry
   Journal                        /api/journal                       journal_entry
   Session prep                   /api/session-prep
   Crisis footer                  /api/crisis-resources
```

### Database schema (MVP)
```
mood_entry(id, mood, energy, anxiety, sleep_hours, note, created_at)
journal_entry(id, title, content, share_with_therapist, created_at)
```
Mood, energy and anxiety are checked to be between 1 and 5 both in the API (Pydantic) and in the database (CHECK constraints).

## 🚀 Getting started

### 1. Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
The API runs at http://localhost:8000, with interactive docs at **http://localhost:8000/docs**.

By default it uses a local SQLite file, so no setup is needed. To use **PostgreSQL** (requires [Docker](https://www.docker.com/)):
```bash
docker compose up -d
# then, before starting the backend (PowerShell):
$env:DATABASE_URL="postgresql+psycopg://sessionbridge:sessionbridge@localhost:5432/sessionbridge"
# Mac/Linux: export DATABASE_URL=postgresql+psycopg://sessionbridge:sessionbridge@localhost:5432/sessionbridge
```

### 2. Frontend (in a second terminal)
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173.

### 3. Tests
```bash
cd backend
pytest
```

## 🔐 Privacy & safety
Mental-health data is among the most sensitive personal data there is (a special category under GDPR Art. 9). Before this app is used with real patients it needs:
- user accounts with secure login, and every user only seeing their own data
- encryption of data in transit (HTTPS) and at rest
- a clear consent flow and the right to export and delete all data
- review by mental-health professionals

SessionBridge **supports** therapy and does not replace it. It does not diagnose and is not an emergency service.

## 🗺️ Roadmap
- [x] Mood check-ins, journal, session prep, crisis footer
- [x] Patient-controlled sharing
- [x] API tests + CI
- [ ] User accounts and login (JWT), data separated per user
- [ ] Mood chart over time
- [ ] Symptom tracking with custom symptoms
- [ ] Exercises from the therapist (e.g. breathing, thought records) and tracking them
- [ ] Therapist view: patient shares a read-only session-prep link
- [ ] Optional local AI summary of the week (runs on-device, e.g. with Ollama)
- [ ] Database migrations with Alembic, Docker setup for the whole app

## 💡 Why I'm building this
Therapy often happens once a week or less, but life happens every day. Thoughts that feel urgent on a Tuesday are often gone by the next appointment. SessionBridge is my attempt to build a simple, private tool that makes sure they don't get lost.

## 👩‍💻 Author
**Amira**, CS student at Leibniz Universität Hannover · [GitHub](https://github.com/amirajnh)
