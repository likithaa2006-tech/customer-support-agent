from sqlalchemy.orm import Session
from app.db.models.escalation import Escalation


def create_escalation(
    question: str,
    order_id: int | None,
    db: Session
):
    escalation = Escalation(
        question=question,
        order_id=order_id,
        status="Pending"
    )

    db.add(escalation)
    db.commit()
    db.refresh(escalation)

    return escalation