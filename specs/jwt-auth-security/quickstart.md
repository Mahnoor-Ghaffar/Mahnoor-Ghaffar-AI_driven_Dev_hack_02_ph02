# Quickstart Guide: JWT Authentication Implementation

## Overview
This guide provides the essential steps to implement JWT-based authentication and authorization in the Todo application.

## Prerequisites
- Node.js and npm for frontend development
- Python 3.11+ for backend development
- Better Auth library installed
- FastAPI and SQLModel configured
- Environment variables set up with `BETTER_AUTH_SECRET`

## Frontend Architecture Setup

### 1. Define App Router Structure
- Create protected and public route segments
- Configure layout components for authenticated vs unauthenticated users
- Set up route protection middleware

### 2. Configure Better Auth with JWT Plugin
- Set up Better Auth in the Next.js App Router
- Enable JWT plugin for token-based authentication
- Configure the shared secret to match backend

### 3. Create Centralized API Client
- Implement API client that automatically attaches JWT to requests
- Handle token expiration and invalidation
- Redirect unauthenticated users to sign-in page

## Frontend Authentication Integration

### 1. Implement Authentication Flows
- Create signup page with form validation
- Create signin page with form validation
- Handle authentication success and failure scenarios
- Implement logout functionality

### 2. Manage Session State
- Persist authentication state across page navigations
- Handle token refresh if needed
- Implement proper cleanup on logout

## Backend Setup (FastAPI)

### 1. Implement JWT Utilities
- Create JWT verification functions
- Load shared secret from environment variables
- Validate token signature and expiration

### 2. Create Authentication Middleware
- Extract JWT from Authorization header
- Verify token and inject user context into requests
- Block unauthenticated requests with 401 errors

### 3. Enforce Authorization in Services
- Validate user ownership for all task operations
- Return 403 Forbidden for cross-user access attempts
- Maintain stateless operation

## Environment Configuration

### Required Variables
```
BETTER_AUTH_SECRET=your-super-secret-jwt-key-change-in-production
DATABASE_URL=your-database-connection-string
```

## Testing Authentication Flow

### 1. Registration Flow
1. User registers via `/auth/signup`
2. System returns JWT token
3. Frontend stores token securely
4. Subsequent API calls include `Authorization: Bearer <token>`

### 2. Authentication Flow
1. User signs in via `/auth/signin`
2. System validates credentials and returns JWT
3. Frontend attaches token to all API requests
4. Backend middleware validates token on each request

### 3. Authorization Flow
1. User requests protected resource
2. Backend extracts and validates JWT
3. System verifies user ownership of requested resource
4. Operation proceeds or returns 403 Forbidden

## Error Handling
- 401 Unauthorized: Missing or invalid token
- 403 Forbidden: Valid token but insufficient permissions
- 404 Not Found: Resource doesn't exist or doesn't belong to user

## Security Best Practices
- Never store secrets in code
- Use strong, random JWT secrets
- Set appropriate token expiration times
- Validate all inputs on both frontend and backend
- Log authentication events for security monitoring