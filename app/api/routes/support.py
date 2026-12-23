from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.db.session import SessionLocal
from app.services.orchestrator import handle_customer_question

router = APIRouter(prefix="/support", tags=["Customer Support"])


class ChatRequest(BaseModel):
    question: str
    order_id: int | None = None


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/chat")
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    print("SUPPORT ROUTE HIT", flush=True)

    return handle_customer_question(
        request.question,
        db,
        request.order_id
    )