
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from app.db.session import engine, Base
from app.db.models.order import Order
from app.db.models.escalation import Escalation

from app.api.routes.orders import router as orders_router
from app.api.routes.support import router as support_router
from app.api.routes.escalations import router as escalations_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Customer Support Agent")

# Serve CSS and JavaScript files
STATIC_DIR = Path(__file__).resolve().parent / "static"
app.mount("/ui", StaticFiles(directory=STATIC_DIR), name="ui")

# Register API routes
app.include_router(orders_router)
app.include_router(support_router)
app.include_router(escalations_router)

# Display the chat interface
@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")

@app.get("/health")
def health_check():
    return {"status": "healthy"}
