#!/usr/bin/env python3
"""
Modified database connection using asyncpg instead of SQLModel
"""

import os
import asyncpg
from contextlib import asynccontextmanager
from typing import AsyncGenerator
import asyncio

# Get database URL from environment or use default
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://neondb_owner:npg_CRJ4FYrZg5GO@ep-withered-night-ahn87n02-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

# Global connection pool
pool = None

async def init_db_pool():
    """Initialize the database connection pool"""
    global pool
    pool = await asyncpg.create_pool(DATABASE_URL)
    print("Database connection pool initialized")

async def close_db_pool():
    """Close the database connection pool"""
    global pool
    if pool:
        await pool.close()

async def get_db() -> AsyncGenerator[asyncpg.Connection, None]:
    """Get a database connection from the pool"""
    async with pool.acquire() as conn:
        yield conn