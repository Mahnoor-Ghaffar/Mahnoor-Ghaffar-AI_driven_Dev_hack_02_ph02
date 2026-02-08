# Database Setup Guide for Neon PostgreSQL

## Overview
This document explains how your application is configured to connect to the Neon PostgreSQL database.

## Configuration Files Updated

### 1. Backend Environment File (`backend/.env`)
- Created a `.env` file with your Neon database connection string
- Contains the `DATABASE_URL` variable pointing to your Neon database
- Also includes other required environment variables like `BETTER_AUTH_SECRET` and `ALLOWED_ORIGINS`

### 2. Database Configuration (`backend/src/database.py`)
- Already configured to read `DATABASE_URL` from environment variables
- Uses connection pooling optimized for Neon PostgreSQL
- Falls back to a localhost URL if environment variable is not set

### 3. Alembic Configuration (Updated)
- Modified `backend/alembic/env.py` to properly import your application models
- Configured to read the database URL from environment variables
- Enables proper migration support with your Neon database

## Database URL
Your application is configured to connect to:
```
postgresql://neondb_owner:npg_CRJ4FYrZg5GO@ep-withered-night-ahn87n02-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
```

## Steps to Complete Setup

1. **Install Dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Run Database Migrations**:
   ```bash
   # Make sure your environment is activated and .env file is present
   alembic upgrade head
   ```

3. **Test the Connection**:
   ```bash
   python test_db_connection.py
   ```

## Connection Pooling Settings
The database connection is configured with:
- Pool size: 10 connections
- Max overflow: 20 connections
- Connection recycling: Every 5 minutes (300 seconds)
- Connection pre-ping: Enabled (verifies connections before use)

## Security Features
- SSL mode: `require` (ensures encrypted connections)
- Channel binding: `require` (adds additional security layer)
- Connection pooling with pre-ping verification

## Troubleshooting
- If you encounter connection issues, verify your internet connection and the database URL
- Make sure the `.env` file is in the `backend/` directory
- Check that all required packages are installed

## Next Steps
Once the database is connected, you can:
- Start the backend server: `uvicorn src.main:app --reload`
- Run database migrations to set up tables
- Access your Todo application API