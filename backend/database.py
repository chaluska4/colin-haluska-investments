import logging
import os

from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./stock_portfolio.db")

# connect_args is SQLite-specific; omit it for PostgreSQL on Render
_connect_args = {"check_same_thread": False} if SQLALCHEMY_DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args=_connect_args)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def ensure_indexes(bind=None) -> None:
    """Add indexes that create_all will not attach to tables that already exist."""
    target = bind or engine
    for table in Base.metadata.sorted_tables:
        for index in table.indexes:
            try:
                index.create(bind=target, checkfirst=True)
            except SQLAlchemyError:
                logging.getLogger("database").warning(
                    "Could not ensure index %s", index.name, exc_info=True
                )


def reset_database():
    from . import models

    db_path = "stock_portfolio.db"
    engine.dispose()
    if os.path.exists(db_path):
        os.remove(db_path)
    models.Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
