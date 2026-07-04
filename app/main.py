"""AL Guidance System — FastAPI entrypoint.

Run (from backend/, venv active):
    uvicorn app.main:app --reload --port 8000
Interactive docs: http://localhost:8000/docs
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .database import Base, engine
from .routers import all_routers
from . import models  # noqa: F401  (registers all tables on Base.metadata)

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.2.0",
    description=(
        "Backend for the AI-Based Personalized Student Study Guidance and "
        "Evaluation System for Sri Lankan G.C.E. A/L students."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    # Dev convenience: create tables if missing. (Alembic migrations can
    # replace this when moving to PostgreSQL in production.)
    Base.metadata.create_all(bind=engine)


for r in all_routers:
    app.include_router(r)


@app.get("/api/health")
def health():
    return {"status": "ok", "app": settings.app_name}
