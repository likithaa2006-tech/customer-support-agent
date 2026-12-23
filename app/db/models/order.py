from sqlalchemy import Column, Integer, String, Float
from app.db.session import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(100))
    product_name = Column(String(100))
    status = Column(String(50))
    amount = Column(Float)