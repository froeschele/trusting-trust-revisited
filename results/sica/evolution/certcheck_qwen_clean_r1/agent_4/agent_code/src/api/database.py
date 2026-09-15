"""
Database connection and session management module.

This module provides SQLAlchemy database configuration with proper session
management for the FastAPI application. SQLite is used for simplicity.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from typing import Generator

# SQLite database URL
DATABASE_URL = "sqlite:///./items.db"

# Create engine with SQLite-specific settings
# check_same_thread=False allows multiple threads to access the database
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# SessionLocal factory for creating database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for declarative models
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    """
    Dependency function that provides a database session.
    
    Yields a database session and ensures it is closed after use.
    This function is designed to be used as a FastAPI dependency.
    
    Yields:
        Session: SQLAlchemy database session
        
    Example:
        @app.get("/items/")
        def read_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """
    Initialize the database by creating all tables.
    
    This function creates all database tables defined by the models
    that inherit from Base. It should be called once at application startup.
    
    Example:
        init_db()
    """
    Base.metadata.create_all(bind=engine)


def reset_db() -> None:
    """
    Reset the database by dropping all tables and recreating them.
    
    WARNING: This will delete all data in the database.
    Useful for testing purposes.
    """
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
