"""Module A: streams, subjects, profile + availability submission."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Stream, Subject
from ..schemas import StreamOut, SubjectOut

router = APIRouter(prefix="/api/onboarding", tags=["onboarding"])


@router.get("/streams", response_model=list[StreamOut])
def list_streams(db: Session = Depends(get_db)):
    return db.query(Stream).all()


@router.get("/streams/{stream_id}/subjects", response_model=list[SubjectOut])
def list_subjects(stream_id: int, db: Session = Depends(get_db)):
    return db.query(Subject).filter(Subject.stream_id == stream_id).all()
