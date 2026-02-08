#!/usr/bin/env python3
"""
Script to initialize the database tables using asyncpg
"""

import os
import asyncio
import asyncpg

# Set the database URL to use Neon
DATABASE_URL = 'postgresql://neondb_owner:npg_CRJ4FYrZg5GO@ep-withered-night-ahn87n02-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require'

# Define the SQL statements to create tables
CREATE_USER_TABLE = """
CREATE TABLE IF NOT EXISTS "user" (
    id VARCHAR(36) PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""

CREATE_TASK_TABLE = """
CREATE TABLE IF NOT EXISTS task (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES "user"(id)
);
"""

async def setup_database():
    try:
        print("Connecting to Neon database...")

        # Connect to the database
        conn = await asyncpg.connect(DATABASE_URL)

        print("Creating tables in Neon database...")

        # Create tables
        await conn.execute(CREATE_USER_TABLE)
        await conn.execute(CREATE_TASK_TABLE)

        print("Tables created successfully!")

        # Close connection
        await conn.close()

        print("Database setup completed successfully!")

    except Exception as e:
        print(f"Error setting up database: {e}")
        print("\nThis could be due to:")
        print("1. Network connectivity issues")
        print("2. Incorrect database credentials")
        print("3. Database permissions")

if __name__ == "__main__":
    asyncio.run(setup_database())