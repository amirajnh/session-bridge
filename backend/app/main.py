"""SessionBridge API.

Run (from the backend folder):  uvicorn app.main:app --reload
API docs:                       http://localhost:8000/docs
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from .routers import journal, moods, session_prep

CRISIS_RESOURCES = {
    "message": "If you are in crisis or thinking about hurting yourself, please reach out now.",
    "resources": [
        {"name": "Emergency (Notruf)", "phone": "112"},
        {"name": "TelefonSeelsorge (24/7, free, anonymous)", "phone": "0800 111 0 111"},
        {"name": "TelefonSeelsorge (alternative number)", "phone": "0800 111 0 222"},
    ],
}


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Creates the tables on startup. Later: replace with Alembic migrations.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="SessionBridge API",
    description="Track moods and thoughts between therapy sessions.",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # the React dev server
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(moods.router)
app.include_router(journal.router)
app.include_router(session_prep.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/crisis-resources")
def crisis_resources():
    """Always available, so the frontend can show help on every page."""
    return CRISIS_RESOURCES
