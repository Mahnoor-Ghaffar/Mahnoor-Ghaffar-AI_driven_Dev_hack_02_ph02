# Secure Todo Full-Stack Web Application

This is a secure, multi-user todo application built with Next.js 16+ (App Router), FastAPI, SQLModel, and Neon Serverless PostgreSQL.

## Features

- **Secure Authentication**: JWT-based authentication with user isolation
- **Task Management**: Add, view, update, delete, and mark tasks as complete/incomplete
- **User Isolation**: Each user sees only their own tasks
- **Full-Stack Solution**: Modern frontend and backend with secure communication

## Tech Stack

- **Frontend**: Next.js 16+ with App Router, TypeScript
- **Backend**: FastAPI, SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: JWT-based with Better Auth
- **Styling**: Tailwind CSS

## Project Structure

```
backend/                 # FastAPI backend
├── src/
│   ├── models/          # Database models
│   ├── services/        # Business logic
│   ├── api/             # API routes
│   ├── middleware/      # Authentication middleware
│   └── main.py          # Main application
├── requirements.txt
└── alembic/             # Database migrations

frontend/                # Next.js frontend
├── src/
│   ├── app/             # Pages and routing
│   ├── components/      # Reusable UI components
│   ├── lib/             # Utilities and API client
│   └── styles/          # Global styles
├── package.json
└── next.config.js
```

## Setup Instructions

### Prerequisites

- Node.js 18+
- Python 3.11+
- PostgreSQL (for local development)

### Local Development

1. **Clone the repository**

```bash
git clone <repository-url>
cd <project-directory>
```

2. **Set up backend**

```bash
cd backend
pip install -r requirements.txt
```

3. **Set up environment variables for backend**

Create a `.env` file in the backend directory:

```
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
BETTER_AUTH_SECRET=your-super-secret-jwt-key-change-in-production
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:3001
```

4. **Set up frontend**

```bash
cd frontend
npm install
```

5. **Set up environment variables for frontend**

Create a `.env.local` file in the frontend directory:

```
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
```

6. **Start the applications**

Backend:
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

Frontend:
```bash
cd frontend
npm run dev
```

## API Endpoints

### Authentication

- `POST /api/auth/signup` - Register a new user
- `POST /api/auth/login` - Authenticate user

### Task Management

- `GET /api/tasks` - Get user's tasks
- `POST /api/tasks` - Create a new task
- `PUT /api/tasks/{id}` - Update a task
- `PATCH /api/tasks/{id}/toggle` - Toggle task completion
- `DELETE /api/tasks/{id}` - Delete a task

## Security Features

- JWT-based authentication
- User isolation at the database level
- Input validation and sanitization
- Rate limiting on authentication endpoints
- Security headers on API responses

## Deployment

The application can be deployed using Docker containers. Use the provided `docker-compose.yml` file to deploy both frontend and backend services.

## License

This project is licensed under the MIT License.