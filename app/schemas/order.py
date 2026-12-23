from pydantic import BaseModel, ConfigDict


class OrderCreate(BaseModel):
    customer_name: str
    product_name: str
    status: str
    amount: float


class OrderResponse(OrderCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)