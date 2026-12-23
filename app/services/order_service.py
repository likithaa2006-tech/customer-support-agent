from sqlalchemy.orm import Session
from app.db.models.order import Order

def get_order_details(order_id: int, db: Session):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        return None

    return {
        "order_id": order.id,
        "customer_name": order.customer_name,
        "product_name": order.product_name,
        "status": order.status,
        "amount": order.amount
    }