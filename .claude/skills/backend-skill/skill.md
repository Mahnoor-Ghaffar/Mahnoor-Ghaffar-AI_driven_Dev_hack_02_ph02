---
name: backend-skill
description: Build and manage backend systems by generating routes, handling requests and responses, and connecting to databases.
---

# Backend Development Skill

## Instructions

1. **Route Generation**
   - Define RESTful API routes
   - Organize routes by feature or resource
   - Use proper HTTP methods (GET, POST, PUT, DELETE)
   - Apply route-level middleware

2. **Request & Response Handling**
   - Validate incoming request data
   - Parse request body, params, and query strings
   - Send structured JSON responses
   - Handle errors with proper status codes

3. **Database Connectivity**
   - Connect backend to a database (SQL or NoSQL)
   - Use environment variables for DB credentials
   - Perform CRUD operations
   - Handle connection errors gracefully

## Best Practices
- Follow REST API naming conventions
- Keep controllers thin and logic reusable
- Validate data before database operations
- Use async/await for non-blocking code
- Handle errors centrally
- Secure sensitive configuration using `.env` files

## Example Structure

```ts
// user.routes.ts
import express from "express";
import { getUsers, createUser } from "./user.controller";

const router = express.Router();

router.get("/users", getUsers);
router.post("/users", createUser);

export default router;
