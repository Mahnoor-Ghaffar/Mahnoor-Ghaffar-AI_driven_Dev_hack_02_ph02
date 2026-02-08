# Data Model: Todo Full-Stack Web Application

## Entity: User

**Description**: Represents a registered user in the system who owns tasks

**Fields**:
- `id`: Primary key, unique identifier (UUID/string)
- `email`: User's email address, unique, required
- `username`: User's display name, unique, required
- `password_hash`: Hashed password (stored securely), required
- `created_at`: Timestamp of account creation, required
- `updated_at`: Timestamp of last update, required

**Validation Rules**:
- Email must be a valid email format
- Username must be 3-50 characters alphanumeric with underscores/hyphens
- Password must meet security requirements (handled by Better Auth)

**Relationships**:
- One-to-many: User has many Tasks

## Entity: Task

**Description**: Represents a single todo item owned by a user

**Fields**:
- `id`: Primary key, unique identifier (UUID/string)
- `title`: Task title/description, required
- `description`: Optional detailed description
- `completed`: Boolean indicating completion status, default false
- `user_id`: Foreign key referencing User.id, required
- `created_at`: Timestamp of task creation, required
- `updated_at`: Timestamp of last update, required

**Validation Rules**:
- Title must be 1-200 characters
- User_id must reference an existing user
- Completed status must be boolean

**State Transitions**:
- `incomplete` → `completed`: When user marks task as complete
- `completed` → `incomplete`: When user marks task as incomplete

**Relationships**:
- Many-to-one: Task belongs to one User (via user_id foreign key)

## Database Schema

### Users Table
```
users (
  id UUID PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  username VARCHAR(50) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
)
```

### Tasks Table
```
tasks (
  id UUID PRIMARY KEY,
  title VARCHAR(200) NOT NULL,
  description TEXT,
  completed BOOLEAN DEFAULT FALSE,
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
)
```

## Indexes
- Index on users.email for fast login lookups
- Index on users.username for profile lookups
- Index on tasks.user_id for efficient filtering by owner
- Index on tasks.completed for filtering completed/incomplete tasks

## Constraints
- Foreign key constraint ensures tasks belong to valid users
- Cascade delete removes all tasks when user is deleted
- Unique constraints prevent duplicate usernames/emails