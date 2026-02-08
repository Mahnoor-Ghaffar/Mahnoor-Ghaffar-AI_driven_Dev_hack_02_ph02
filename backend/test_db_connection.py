#!/usr/bin/env python3
"""
Test script to verify database connection with Neon PostgreSQL
"""

import os
from sqlalchemy import text
from src.database import engine

def test_database_connection():
    print("Testing database connection...")

    try:
        # Attempt to connect to the database
        with engine.connect() as conn:
            # Execute a simple query
            result = conn.execute(text("SELECT 1"))
            row = result.fetchone()

            if row:
                print(f"✅ Successfully connected to database!")
                print(f"   Connection test result: {row[0]}")
                print(f"   Database URL: {os.getenv('DATABASE_URL', '')[:50]}...")
            else:
                print("❌ Failed to get result from database")

    except Exception as e:
        print(f"❌ Database connection failed: {str(e)}")
        return False

    return True

if __name__ == "__main__":
    # Load environment variables from .env file
    from dotenv import load_dotenv
    load_dotenv('.env')

    print("🔍 Testing Neon PostgreSQL Database Connection")
    print("="*50)

    # Run the test
    success = test_database_connection()

    if success:
        print("\n🎉 Database connection test completed successfully!")
        print("Your Neon PostgreSQL database is properly configured.")
    else:
        print("\n💥 Database connection test failed!")
        print("Please check your DATABASE_URL in the .env file.")