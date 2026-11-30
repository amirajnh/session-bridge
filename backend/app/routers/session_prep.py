"""The core idea of SessionBridge: before each therapy session, collect what
happened since the last one into a short overview the patient can review."""

from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/api/session-prep", tags=["session prep"])


def _average(values: list[int]) -> float | None:
    return round(sum(values) / len(values), 1) if values else None


def _as_utc(value: datetime) -> datetime:
    # SQLite returns naive datetimes; treat them as UTC.
    return value if value.tzinfo else value.replace(tzinfo=timezone.utc)


@router.get("", response_model=schemas.SessionPrep)
def session_prep(since: datetime | None = None, db: Session = Depends(get_db)):
    """Summary since `since` (default: the last 7 days)."""
    since = _as_utc(since) if since else datetime.now(timezone.utc) - timedelta(days=7)

    moods = db.scalars(
        select(models.MoodEntry).where(models.MoodEntry.created_at >= since)
    ).all()
    journal = db.scalars(
        select(models.JournalEntry)
        .where(models.JournalEntry.created_at >= since)
        .order_by(models.JournalEntry.created_at)
    ).all()

    lowest = min(moods, key=lambda m: m.mood) if moods else None
    shared = [entry for entry in journal if entry.share_with_therapist]

    return schemas.SessionPrep(
        since=since,
        check_in_count=len(moods),
        average_mood=_average([m.mood for m in moods]),
        average_energy=_average([m.energy for m in moods]),
        average_anxiety=_average([m.anxiety for m in moods]),
        lowest_mood_day=lowest.created_at if lowest else None,
        shared_journal_entries=shared,
        private_journal_count=len(journal) - len(shared),
    )
