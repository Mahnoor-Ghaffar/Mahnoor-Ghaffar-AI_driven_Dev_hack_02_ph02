# Quickstart Guide: Todo Full-Stack Web Application

## Prerequisites

- Node.js 18+ for frontend
- Python 3.11+ for backend
- PostgreSQL (Neon Serverless) account
- Better Auth account/credentials

## Environment Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <project-directory>
   ```

2. **Set up environment variables**
   Create `.env` files in both frontend and backend directories:

   **Backend (.env)**:
   ```
   DATABASE_URL="postgresql://username:password@host:port/database"
   BETTER_AUTH_SECRET="your-jwt-secret-key-here"
   ```

   **Frontend (.env.local)**:
   ```
   NEXT_PUBLIC_BETTER_AUTH_URL="http://localhost:8000"
   NEXT_PUBLIC_API_BASE_URL="http://localhost:8000/api"
   ```

## Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations**
   ```bash
   alembic upgrade head
   ```

4. **Start the backend server**
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

## Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm run dev
   ```

## Running the Application

1. **Start the backend server** (port 8000)
   ```bash
   cd backend && uvicorn src.main:app --reload --port 8000
   ```

2. **In a new terminal, start the frontend** (port 3000)
   ```bash
   cd frontend && npm run dev
   ```

3. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Key Features

- **User Registration**: Create new accounts at `/auth/signup`
- **User Login**: Sign in at `/auth/login`
- **Task Management**: View, create, update, and delete tasks at `/dashboard`
- **Responsive UI**: Works on desktop and mobile devices

## API Endpoints

- `POST /api/auth/signup` - Create new user
- `POST /api/auth/login` - Authenticate user
- `GET /api/tasks` - Get user's tasks
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/{id}` - Update task
- `PATCH /api/tasks/{id}/toggle` - Toggle task completion
- `DELETE /api/tasks/{id}` - Delete task

## Development Commands

**Backend**:
- Run tests: `pytest`
- Format code: `black .`
- Check types: `mypy .`

**Frontend**:
- Run tests: `npm test`
- Build for production: `npm run build`
- Lint code: `npm run lint`

## Troubleshooting

- **Database Connection Issues**: Verify DATABASE_URL is correct
- **JWT Validation Errors**: Check that BETTER_AUTH_SECRET matches between frontend and backend
- **CORS Issues**: Ensure frontend and backend URLs are properly configured
- **Authentication Failures**: Verify Better Auth is properly configured