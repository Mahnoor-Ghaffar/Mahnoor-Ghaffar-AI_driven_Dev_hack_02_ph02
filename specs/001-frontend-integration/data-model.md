# Data Model: Frontend Integration for Todo Application

## Frontend State Models

### Authentication State
- `isAuthenticated`: Boolean indicating current authentication status
- `user`: Current user object (null if not authenticated)
- `token`: JWT token string (null if not authenticated)
- `isLoading`: Boolean indicating ongoing authentication operation
- `error`: Error message if authentication failed

### Task State
- `tasks`: Array of task objects
- `loading`: Boolean indicating if tasks are being fetched
- `error`: Error message if task operations failed
- `selectedTask`: Currently selected task for editing (null if none)

### API Client Configuration
- `baseURL`: Backend API base URL
- `defaultHeaders`: Default headers for all requests
- `timeout`: Request timeout duration
- `interceptors`: Request/response interceptors for token handling

## UI Component Data Structures

### Task Display Item
- `id`: String, unique identifier from backend
- `title`: String, task title
- `description`: String, task description
- `completed`: Boolean, completion status
- `createdAt`: String, creation timestamp
- `updatedAt`: String, last update timestamp

### Form State Objects
- `formData`: Object containing current form field values
- `errors`: Object containing field-specific validation errors
- `isSubmitting`: Boolean indicating form submission status
- `submitSuccess`: Boolean indicating successful submission

### API Response Models

#### Authentication Response
```json
{
  "user": {
    "id": "uuid",
    "email": "string",
    "username": "string"
  },
  "token": "jwt-token-string",
  "expiresAt": "iso-date-string"
}
```

#### Task Response
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "completed": "boolean",
  "userId": "uuid",
  "createdAt": "iso-date-string",
  "updatedAt": "iso-date-string"
}
```

#### Error Response
```json
{
  "error": "string",
  "message": "string",
  "code": "string"
}
```

## Validation Rules

### Form Validation
- Email field: Must be valid email format
- Password field: Minimum 8 characters, with uppercase, lowercase, and special character requirements
- Title field: Required, maximum 255 characters
- Description field: Optional, maximum 1000 characters

### API Request Validation
- All authenticated requests must include valid JWT token
- Request payloads must conform to expected schema
- Required fields must be present in all requests
- Field length limits must be enforced

## State Transitions

### Authentication States
1. **Unauthenticated** → User has no valid JWT token
2. **Authenticating** → System is processing login/signup request
3. **Authenticated** → User has valid JWT token and session
4. **Auth Error** → Authentication attempt failed

### Task Operation States
1. **Idle** → No task operations in progress
2. **Loading** → Fetching tasks from backend
3. **Creating** → Creating new task
4. **Updating** → Updating existing task
5. **Deleting** → Deleting task
6. **Error** → Task operation failed

### UI Component States
1. **Initial** → Component mounted, no data loaded
2. **Loading** → Data being fetched
3. **Loaded** → Data successfully loaded
4. **Error** → Data fetch failed
5. **Submitting** → Form submission in progress

## Relationships

### Component-State Relationships
- Authentication state affects route access and UI rendering
- Task state affects dashboard content and user interactions
- Form state affects UI validation and submission handling
- Loading states affect UI feedback and user experience

### API-Component Relationships
- Authentication components interact with auth endpoints
- Dashboard components interact with task endpoints
- Form components handle data submission to respective endpoints
- Error components display messages from API responses