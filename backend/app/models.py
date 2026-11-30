"""Database tables.

Schema (MVP, single user for now; users + auth come in a later step):

    mood_entry(id, mood, energy, anxiety, sleep_hours, note, created_at)
    journal_entry(id, title, content, share_with_therapist, created_at)
"""

from datetime import datetime, timezone

from sqlalchemy import Boolean, CheckConstraint, DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class MoodEntry(Base):
    """A quick daily check-in: how am I feeling right now?"""

    __tablename__ = "mood_entry"
    __table_args__ = (
        CheckConstraint("mood BETWEEN 1 AND 5", name="mood_range"),
        CheckConstraint("energy BETWEEN 1 AND 5", name="energy_range"),
        CheckConstraint("anxiety BETWEEN 1 AND 5", name="anxiety_range"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    mood: Mapped[int] = mapped_column(Integer)        # 1 = very low ... 5 = very good
    energy: Mapped[int] = mapped_column(Integer)      # 1 = exhausted ... 5 = full of energy
    anxiety: Mapped[int] = mapped_column(Integer)     # 1 = calm ... 5 = very anxious
    sleep_hours: Mapped[float | None] = mapped_column(Float, nullable=True)
    note: Mapped[str | None] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class JournalEntry(Base):
    """A free-text thought the patient wants to remember for the next session."""

    __tablename__ = "journal_entry"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    content: Mapped[str] = mapped_column(Text)
    # The patient decides what the therapist may see.
    share_with_therapist: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
