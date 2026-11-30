"""Session prep: YOUR TASK (the core idea of SessionBridge).

Before each therapy session, collect what happened since the last one into a
short overview the patient can review. The response shape is already defined
in schemas.SessionPrep.

Check your work with:  pytest tests/test_session_prep.py
"""

from datetime import datetime, timedelta, timezone  # noqa: F401

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select  # noqa: F401
from sqlalchemy.orm import Session

from .. import models, schemas  # noqa: F401
from ..database import get_db

router = APIRouter(prefix="/api/session-prep", tags=["session prep"])


@router.get("", response_model=schemas.SessionPrep)
def session_prep(since: datetime | None = None, db: Session = Depends(get_db)):
    """Summary of everything since `since` (default: the last 7 days).

    Steps:
    1. If `since` is None, use "now minus 7 days" (in UTC).
    2. Load all MoodEntry rows with created_at >= since.
    3. Load all JournalEntry rows with created_at >= since.
    4. Calculate the averages (rounded to 1 decimal, None if there are no check-ins)
       and find the check-in with the lowest mood.
    5. Only SHARED journal entries go into `shared_journal_entries`.
       Private ones are only counted (`private_journal_count`), never shown.
    6. Return a schemas.SessionPrep(...)
    """
    # TODO
    raise HTTPException(status_code=501, detail="Not implemented yet")
