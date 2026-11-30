import pytest
from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.config import settings
from app.db import Base, get_db
from app.main import app
from app import models

test_engine = create_engine(settings.test_database_url, echo= True)
SessionLocal = sessionmaker(bind=test_engine, autoflush=False, expire_on_commit=False)


def override_get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture(autouse=True)
def clean_db():
    with test_engine.begin() as conn:
        conn.execute(text("TRUNCATE readings RESTART IDENTITY"))
    yield

app.dependency_overrides[get_db] = override_get_db

Base.metadata.create_all(test_engine)

