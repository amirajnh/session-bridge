"""Journal endpoints: YOUR TASK.

Use routers/moods.py as your example: it does the same things for mood check-ins.
The table (models.JournalEntry) and the data shapes (schemas.JournalEntryCreate /
schemas.JournalEntryOut) already exist.

Check your work with:  pytest tests/test_journal.py
"""

from fastapi import APIRouter, Depends, HTTPException  # noqa: F401
from sqlalchemy import select  # noqa: F401
from sqlalchemy.orm import Session

from .. import models, schemas  # noqa: F401
from ..database import get_db

router = APIRouter(prefix="/api/journal", tags=["journal"])


@router.post("", response_model=schemas.JournalEntryOut, status_code=201)
def create_entry(entry: schemas.JournalEntryCreate, db: Session = Depends(get_db)):
    """Save a new journal entry."""
    # TODO: create a models.JournalEntry from `entry`, add it, commit, refresh, return it
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("", response_model=list[schemas.JournalEntryOut])
def list_entries(limit: int = 50, db: Session = Depends(get_db)):
    """Return the newest entries first."""
    # TODO: select JournalEntry ordered by created_at (newest first), limited to `limit`
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.patch("/{entry_id}/share", response_model=schemas.JournalEntryOut)
def set_shared(entry_id: int, share: bool, db: Session = Depends(get_db)):
    """Let the patient decide (and change their mind) about sharing an entry."""
    # TODO: find the entry (404 if it doesn't exist), set share_with_therapist, commit
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.delete("/{entry_id}", status_code=204)
def delete_entry(entry_id: int, db: Session = Depends(get_db)):
    """Delete an entry (404 if it doesn't exist)."""
    # TODO
    raise HTTPException(status_code=501, detail="Not implemented yet")
