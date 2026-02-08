# API Contracts: Todo Full-Stack Web Application

## Authentication Endpoints

### POST /api/auth/signup
**Description**: Register a new user account

**Request**:
```json
{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "securePassword123"
}
```

**Response (201)**:
```json
{
  "success": true,
  "user": {
    "id": "uuid-string",
    "email": "user@example.com",
    "username": "johndoe"
  },
  "token": "jwt-token-string"
}
```

**Response (400)**:
```json
{
  "error": "Invalid input data",
  "details": ["email required", "password too weak"]
}
```

**Response (409)**:
```json
{
  "error": "User already exists"
}
```

### POST /api/auth/login
**Description**: Authenticate user and return JWT token

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response (200)**:
```json
{
  "success": true,
  "user": {
    "id": "uuid-string",
    "email": "user@example.com",
    "username": "johndoe"
  },
  "token": "jwt-token-string"
}
```

**Response (401)**:
```json
{
  "error": "Invalid credentials"
}
```

## Task Management Endpoints

### GET /api/tasks
**Description**: Retrieve all tasks for authenticated user

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Response (200)**:
```json
{
  "tasks": [
    {
      "id": "uuid-string",
      "title": "Sample task",
      "description": "Task description",
      "completed": false,
      "created_at": "2026-01-31T10:00:00Z",
      "updated_at": "2026-01-31T10:00:00Z"
    }
  ]
}
```

**Response (401)**:
```json
{
  "error": "Unauthorized - Invalid or missing token"
}
```

### POST /api/tasks
**Description**: Create a new task for authenticated user

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Request**:
```json
{
  "title": "New task",
  "description": "Task description (optional)"
}
```

**Response (201)**:
```json
{
  "task": {
    "id": "uuid-string",
    "title": "New task",
    "description": "Task description (optional)",
    "completed": false,
    "user_id": "authenticated-user-id",
    "created_at": "2026-01-31T10:00:00Z",
    "updated_at": "2026-01-31T10:00:00Z"
  }
}
```

**Response (400)**:
```json
{
  "error": "Invalid input data",
  "details": ["title required"]
}
```

**Response (401)**:
```json
{
  "error": "Unauthorized - Invalid or missing token"
}
```

### PUT /api/tasks/{task_id}
**Description**: Update an existing task for authenticated user

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Request**:
```json
{
  "title": "Updated task title (optional)",
  "description": "Updated description (optional)",
  "completed": true
}
```

**Response (200)**:
```json
{
  "task": {
    "id": "uuid-string",
    "title": "Updated task title",
    "description": "Updated description",
    "completed": true,
    "user_id": "authenticated-user-id",
    "created_at": "2026-01-31T10:00:00Z",
    "updated_at": "2026-01-31T11:00:00Z"
  }
}
```

**Response (401)**:
```json
{
  "error": "Unauthorized - Invalid or missing token"
}
```

**Response (403)**:
```json
{
  "error": "Forbidden - Cannot access another user's task"
}
```

**Response (404)**:
```json
{
  "error": "Task not found"
}
```

### PATCH /api/tasks/{task_id}/toggle
**Description**: Toggle completion status of a task for authenticated user

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Response (200)**:
```json
{
  "task": {
    "id": "uuid-string",
    "title": "Task title",
    "description": "Task description",
    "completed": true,
    "user_id": "authenticated-user-id",
    "created_at": "2026-01-31T10:00:00Z",
    "updated_at": "2026-01-31T11:00:00Z"
  }
}
```

**Response (401)**:
```json
{
  "error": "Unauthorized - Invalid or missing token"
}
```

**Response (403)**:
```json
{
  "error": "Forbidden - Cannot access another user's task"
}
```

**Response (404)**:
```json
{
  "error": "Task not found"
}
```

### DELETE /api/tasks/{task_id}
**Description**: Delete a task for authenticated user

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Response (204)**:
```
No content
```

**Response (401)**:
```json
{
  "error": "Unauthorized - Invalid or missing token"
}
```

**Response (403)**:
```json
{
  "error": "Forbidden - Cannot access another user's task"
}
```

**Response (404)**:
```json
{
  "error": "Task not found"
}
```

## Error Response Format

All error responses follow this standard format:
```json
{
  "error": "Human-readable error message",
  "details": ["optional", "error", "details"]
}
```

## Authentication Requirements

- All task endpoints require valid JWT in Authorization header
- Token must be in format: `Bearer {jwt-token}`
- Invalid/expired tokens return 401 Unauthorized
- Valid token but unauthorized access returns 403 Forbidden