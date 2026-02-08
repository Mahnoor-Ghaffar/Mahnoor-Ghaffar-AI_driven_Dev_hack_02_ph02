---
name: database-skill
description: Design and manage databases including table creation, migrations, and scalable schema design.
---

# Database Design & Management

## Instructions

1. **Schema Design**
   - Identify entities and relationships
   - Normalize data where appropriate
   - Define primary and foreign keys
   - Choose correct data types

2. **Table Creation**
   - Create tables with clear naming conventions
   - Add constraints (NOT NULL, UNIQUE)
   - Use indexes for frequently queried columns
   - Apply relational integrity rules

3. **Database Migrations**
   - Create versioned migration files
   - Apply and rollback migrations safely
   - Keep schema in sync across environments
   - Avoid manual production changes

## Best Practices
- Follow consistent naming conventions
- Keep schemas simple and readable
- Use migrations for all schema changes
- Index only when necessary
- Design for scalability and future changes
- Back up data before major migrations

## Example Structure

```sql
-- users table
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- migration example
ALTER TABLE users
ADD COLUMN is_active BOOLEAN DEFAULT true;
