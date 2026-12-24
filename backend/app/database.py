from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime, timezone

DATABASE_URL = "sqlite:///./sitechain.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class DailyUpdateRecord(Base):
    __tablename__ = "daily_updates"

    id = Column(Integer, primary_key=True, index=True)
    activity = Column(String, nullable=False)
    description = Column(String, nullable=False)
    reported_pct = Column(Float, nullable=True)
    accepted_pct = Column(Float, default=0.0)
    labour_count = Column(Integer, nullable=True)
    status = Column(String, default="SUBMITTED")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
