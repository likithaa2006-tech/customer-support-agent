from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime, timezone
from app.db.session import Base


class Escalation(Base):
    __tablename__ = "escalations"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(Text, nullable=False)
    order_id = Column(Integer, nullable=True)
    status = Column(String(50), default="Pending")
    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )