from fastapi import FastAPI
from app.db.session import engine, Base
from app.db.models.order import Order
from app.api.routes.orders import router as orders_router
from app.api.routes.support import router as support_router
from app.api.routes.support import router as support_router
from app.db.models.escalation import Escalation
from app.api.routes.escalations import router as escalations_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Customer Support Agent")


app.include_router(orders_router)
app.include_router(support_router)
app.include_router(escalations_router)
@app.get("/")
def home():
    return {
        "message": "Welcome to Customer Support Agent",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}