from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import Optional

from .database import init_db, SessionLocal, DailyUpdateRecord
from .llm_pipeline import llm_pipeline

app = FastAPI(
    title="SiteChain V2.0 API",
    description="FastAPI backend with Hugging Face Transformer inference & evidence-gated construction workflows.",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.on_event("startup")
def on_startup():
    init_db()


class ParseNoteRequest(BaseModel):
    note: str


class DailyUpdateCreate(BaseModel):
    activity: str
    description: str
    reported_pct: Optional[float] = None
    labour_count: Optional[int] = None


@app.get("/health")
def health():
    return {"status": "ok", "service": "sitechain-backend", "model": llm_pipeline.model_name}


@app.post("/api/v1/ai/parse-daily-note")
def parse_daily_note(payload: ParseNoteRequest):
    return llm_pipeline.parse_daily_note(payload.note)


@app.get("/api/v1/daily-updates")
def list_daily_updates(db: Session = Depends(get_db)):
    return db.query(DailyUpdateRecord).all()


@app.post("/api/v1/daily-updates")
def create_daily_update(payload: DailyUpdateCreate, db: Session = Depends(get_db)):
    record = DailyUpdateRecord(
        activity=payload.activity,
        description=payload.description,
        reported_pct=payload.reported_pct,
        labour_count=payload.labour_count,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record
