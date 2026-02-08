# Data Model: JWT-Based Authentication and Authorization System

## JWT Token Structure

### Token Payload Fields
- `sub` (Subject): User's unique identifier (UUID)
- `email`: User's email address
- `username`: User's username
- `iat` (Issued At): Timestamp when token was issued
- `exp` (Expiration): Timestamp when token expires
- `jti` (JWT ID): Unique identifier for the token (optional, for advanced scenarios)

### Token Metadata
- Algorithm: HS256 (HMAC with SHA-256)
- Secret: Stored in `BETTER_AUTH_SECRET` environment variable
- Expiration: 24 hours (configurable based on security requirements)

## User Session Context

### Authenticated User Object
- `user_id`: UUID from JWT token
- `email`: Email from JWT token
- `username`: Username from JWT token
- `is_authenticated`: Boolean indicating authentication status
- `token_expiry`: Expiration time from JWT token

## Frontend State Models

### Authentication State
- `isAuthenticated`: Boolean indicating current authentication status
- `user`: Current user object (null if not authenticated)
- `token`: JWT token string (null if not authenticated)
- `isLoading`: Boolean indicating ongoing authentication operation
- `error`: Error message if authentication failed

### API Client Configuration
- `baseURL`: Backend API base URL
- `defaultHeaders`: Default headers for all requests
- `timeout`: Request timeout duration
- `interceptors`: Request/response interceptors for token handling

## API Request Extensions

### Enhanced Request Object
- `current_user`: Authenticated user context extracted from JWT
- `has_valid_token`: Boolean indicating if request has valid JWT
- `token_validation_error`: Error details if token validation failed

## Error Response Models

### Authentication Error Response
```json
{
  "error": "unauthorized",
  "message": "Valid authentication token required",
  "code": "AUTH_001",
  "timestamp": "2026-02-01T10:00:00Z"
}
```

### Authorization Error Response
```json
{
  "error": "forbidden",
  "message": "Insufficient permissions to access this resource",
  "code": "AUTH_002",
  "timestamp": "2026-02-01T10:00:00Z"
}
```

## Validation Rules

### JWT Token Validation
- Must have valid signature matching `BETTER_AUTH_SECRET`
- Must not be expired (exp > current time)
- Must have required fields (sub, iat, exp)
- Subject field must correspond to valid user in database

### User Isolation Validation
- Requested resource owner ID must match authenticated user ID
- User can only access resources where owner_id equals user_id
- Bulk operations must validate ownership for each resource

## State Transitions

### Authentication States
1. **Unauthenticated** → User has no valid JWT token
2. **Token Validating** → System is validating JWT token
3. **Authenticated** → User has valid JWT token with valid user identity
4. **Expired/Invalid** → Token has expired or is invalid

### Token Lifecycle
1. **Issued** → Token created during authentication
2. **Active** → Token is valid and can be used for requests
3. **Expired** → Token has surpassed expiration time
4. **Revoked** → Token has been invalidated (advanced feature)

## Relationships

### User-Task Ownership
- Each Task entity has a `user_id` field linking to User
- All task operations must validate that `task.user_id` matches `current_user.id`
- Cross-user access attempts result in 403 Forbidden responses

### Token-User Mapping
- JWT token `sub` field maps to User `id` field
- Token validation verifies that user with `id=token.sub` exists and is active
- No direct database storage of active tokens (stateless design)