from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.db.models.escalation import Escalation

router = APIRouter(
    prefix="/escalations",
    tags=["Escalations"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def get_escalations(db: Session = Depends(get_db)):
    return db.query(Escalation).order_by(
        Escalation.id.desc()
    ).all()