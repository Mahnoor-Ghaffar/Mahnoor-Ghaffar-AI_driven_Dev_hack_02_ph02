#!/usr/bin/env python3
"""
Script to initialize the database with required tables
"""

from src.database import engine
from src.models.user import User
from src.models.task import Task
from sqlmodel import SQLModel

def create_tables():
    """Create all database tables"""
    print("Creating database tables...")

    # Create all tables
    SQLModel.metadata.create_all(bind=engine)

    print("Database tables created successfully!")

if __name__ == "__main__":
    create_tables()