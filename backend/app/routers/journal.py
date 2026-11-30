from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/api/journal", tags=["journal"])


@router.post("", response_model=schemas.JournalEntryOut, status_code=201)
def create_entry(entry: schemas.JournalEntryCreate, db: Session = Depends(get_db)):
    db_entry = models.JournalEntry(**entry.model_dump())
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry


@router.get("", response_model=list[schemas.JournalEntryOut])
def list_entries(limit: int = 50, db: Session = Depends(get_db)):
    query = select(models.JournalEntry).order_by(models.JournalEntry.created_at.desc()).limit(limit)
    return db.scalars(query).all()


@router.patch("/{entry_id}/share", response_model=schemas.JournalEntryOut)
def set_shared(entry_id: int, share: bool, db: Session = Depends(get_db)):
    """Let the patient decide (and change their mind) about sharing an entry."""
    entry = db.get(models.JournalEntry, entry_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="Journal entry not found")
    entry.share_with_therapist = share
    db.commit()
    db.refresh(entry)
    return entry


@router.delete("/{entry_id}", status_code=204)
def delete_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.get(models.JournalEntry, entry_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="Journal entry not found")
    db.delete(entry)
    db.commit()
