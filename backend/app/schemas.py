"""Request and response shapes for the API (validated by Pydantic)."""

from datetime import datetime, timezone
from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict, Field


def _ensure_utc(value: datetime) -> datetime:
    # SQLite forgets the timezone; all times are stored in UTC, so add it back.
    # Without this, browsers would show the times shifted by the local offset.
    return value if value.tzinfo else value.replace(tzinfo=timezone.utc)


UTCDateTime = Annotated[datetime, AfterValidator(_ensure_utc)]


class MoodEntryCreate(BaseModel):
    mood: int = Field(ge=1, le=5)
    energy: int = Field(ge=1, le=5)
    anxiety: int = Field(ge=1, le=5)
    sleep_hours: float | None = Field(default=None, ge=0, le=24)
    note: str | None = Field(default=None, max_length=500)


class MoodEntryOut(MoodEntryCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: UTCDateTime


class JournalEntryCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)
    share_with_therapist: bool = False


class JournalEntryOut(JournalEntryCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: UTCDateTime


class SessionPrep(BaseModel):
    """Overview of the time since the last session, reviewed by the patient."""

    since: datetime
    check_in_count: int
    average_mood: float | None
    average_energy: float | None
    average_anxiety: float | None
    lowest_mood_day: UTCDateTime | None
    shared_journal_entries: list[JournalEntryOut]
    private_journal_count: int
