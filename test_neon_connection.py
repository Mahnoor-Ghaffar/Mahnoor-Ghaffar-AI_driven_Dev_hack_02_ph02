#!/usr/bin/env python3
"""
Simple test script to check if the database connection works with Neon
"""

import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

# Set the database URL to use Neon
os.environ['DATABASE_URL'] = 'postgresql://neondb_owner:npg_CRJ4FYrZg5GO@ep-withered-night-ahn87n02-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require'

try:
    from backend.src.database import engine
    from sqlalchemy import text

    print("Testing connection to Neon database...")

    # Test the connection
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))
        version = result.fetchone()
        print(f"Connected successfully! Database version: {version[0]}")

    print("\nNeon database connection successful!")

except Exception as e:
    print(f"Error connecting to database: {e}")
    print("\nThis indicates that either:")
    print("1. Required packages (SQLAlchemy, psycopg2) are not installed")
    print("2. Network connection to Neon database is not available")
    print("3. Database credentials are incorrect")