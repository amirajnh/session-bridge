from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/api/moods", tags=["mood check-ins"])


@router.post("", response_model=schemas.MoodEntryOut, status_code=201)
def create_mood(entry: schemas.MoodEntryCreate, db: Session = Depends(get_db)):
    db_entry = models.MoodEntry(**entry.model_dump())
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry


@router.get("", response_model=list[schemas.MoodEntryOut])
def list_moods(limit: int = 50, db: Session = Depends(get_db)):
    query = select(models.MoodEntry).order_by(models.MoodEntry.created_at.desc()).limit(limit)
    return db.scalars(query).all()


@router.delete("/{entry_id}", status_code=204)
def delete_mood(entry_id: int, db: Session = Depends(get_db)):
    entry = db.get(models.MoodEntry, entry_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="Check-in not found")
    db.delete(entry)
    db.commit()
