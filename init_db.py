#!/usr/bin/env python3
"""
Database initialization script for the Todo App
This script creates all tables in the database.
"""

import os
import sys
from pathlib import Path

# Add the src directory to the path so we can import our modules
sys.path.append(str(Path(__file__).parent / "backend"))

def init_db():
    print("Initializing database tables...")

    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv('backend/.env')

    # Import after adding to path
    from src.database import engine
    from sqlmodel import SQLModel
    from src.models.user import User
    from src.models.task import Task

    try:
        # Create all tables
        SQLModel.metadata.create_all(engine)
        print("✅ Database tables created successfully!")
        print("- User table")
        print("- Task table")
        print("\nThe database is now ready for use.")

    except Exception as e:
        print(f"❌ Error initializing database: {str(e)}")
        return False

    return True

if __name__ == "__main__":
    print("🚀 Initializing Todo App Database")
    print("="*40)

    success = init_db()

    if success:
        print("\n🎉 Database initialization completed successfully!")
        print("Your Neon PostgreSQL database is ready for the Todo application.")
    else:
        print("\n💥 Database initialization failed!")
        print("Please check your database configuration and try again.")