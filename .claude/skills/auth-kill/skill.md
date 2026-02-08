---
name: auth-skill
description: Implement secure authentication systems including signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Authentication & Authorization Skill

## Instructions

1. **User Authentication Flow**
   - User signup with email and password
   - Secure user signin
   - Proper error handling for invalid credentials
   - Session or token-based authentication

2. **Password Security**
   - Hash passwords using bcrypt or argon2
   - Never store plain text passwords
   - Use strong salting and hashing rounds

3. **JWT Token Management**
   - Generate access tokens on login
   - Store secrets securely using environment variables
   - Set token expiration
   - Verify tokens for protected routes

4. **Better Auth Integration**
   - Configure Better Auth provider
   - Handle authentication callbacks
   - Integrate with frontend securely
   - Manage user sessions effectively

## Best Practices
- Always hash passwords before storing
- Use HTTPS for authentication routes
- Set short-lived access tokens
- Implement refresh tokens if needed
- Protect sensitive routes with middleware
- Follow OWASP authentication guidelines

## Example flow

```ts
// Signup
User → Hash Password → Save User

// Signin
User → Verify Password → Generate JWT

// Protected Route
Request → Verify JWT → Allow Access
