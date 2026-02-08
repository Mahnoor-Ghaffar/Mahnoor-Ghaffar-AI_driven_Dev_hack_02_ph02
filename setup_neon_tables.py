#!/usr/bin/env python3
"""
Script to initialize the database tables using raw SQL
"""

import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

# Set the database URL to use Neon
os.environ['DATABASE_URL'] = 'postgresql://neondb_owner:npg_CRJ4FYrZg5GO@ep-withered-night-ahn87n02-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require'

# Define the SQL statements to create tables
CREATE_USER_TABLE = """
CREATE TABLE IF NOT EXISTS user (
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
    FOREIGN KEY (user_id) REFERENCES user(id)
);
"""

try:
    import psycopg2
    from urllib.parse import urlparse

    # Parse the database URL
    db_url = os.environ['DATABASE_URL']
    parsed = urlparse(db_url)

    # Connect to the database
    conn = psycopg2.connect(
        host=parsed.hostname,
        port=parsed.port,
        database=parsed.path.lstrip('/'),
        user=parsed.username,
        password=parsed.password,
        sslmode='require'
    )

    cursor = conn.cursor()

    print("Creating tables in Neon database...")

    # Create tables
    cursor.execute(CREATE_USER_TABLE)
    cursor.execute(CREATE_TASK_TABLE)

    # Commit changes
    conn.commit()

    print("Tables created successfully!")

    # Close connection
    cursor.close()
    conn.close()

    print("Database setup completed successfully!")

except ImportError:
    print("psycopg2 is not installed. Please install it with: pip install psycopg2-binary")
except Exception as e:
    print(f"Error setting up database: {e}")
    print("\nThis could be due to:")
    print("1. Network connectivity issues")
    print("2. Incorrect database credentials")
    print("3. Missing dependencies")