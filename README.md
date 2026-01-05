# Phase II: Full-Stack Todo Application

A modern, secure, multi-user todo web application with JWT authentication, persistent storage, and responsive UI.

## Technology Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 16+ (App Router), TypeScript, Tailwind CSS |
| Backend | FastAPI (Python) |
| Database | Neon Serverless PostgreSQL |
| ORM | SQLModel |
| Auth | Better Auth with JWT tokens |

## Project Structure

```
New folder/
├── backend/                    # FastAPI backend
│   ├── src/
│   │   ├── api/
│   │   │   ├── deps/          # JWT verification, ownership
│   │   │   └── routes/        # Auth and task endpoints
│   │   ├── db/                # Database connection
│   │   └── models/            # SQLModel entities
│   ├── requirements.txt
│   └── pyproject.toml
├── frontend/                   # Next.js frontend
│   ├── src/
│   │   ├── app/
│   │   │   ├── signin/        # Sign in page
│   │   │   ├── signup/        # Sign up page
│   │   │   └── tasks/         # Task management pages
│   │   ├── components/        # UI components
│   │   └── lib/               # Auth & API clients
│   ├── package.json
│   └── tsconfig.json
└── specs/                      # Specification documents
```

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL database (Neon or local)

### Backend Setup

1. Navigate to backend directory:
   ```bash
   cd backend
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create `.env` file from example:
   ```bash
   cp .env.example .env
   ```

4. Configure environment variables in `.env`:
   ```env
   DATABASE_URL="postgresql://user:pass@ep-xxx.neon.tech/neondb"
   BETTER_AUTH_SECRET="your-32-character-minimum-secret-key"
   JWT_ALGORITHM="HS256"
   ACCESS_TOKEN_EXPIRE_MINUTES=15
   ```

5. Run the backend server:
   ```bash
   python -m uvicorn src.main:app --reload --port 8000
   ```

### Frontend Setup

1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create `.env.local` file from example:
   ```bash
   cp .env.example .env.local
   ```

4. Configure environment variables:
   ```env
   NEXT_PUBLIC_API_URL="http://localhost:8000"
   BETTER_AUTH_SECRET="your-32-character-minimum-secret-key"
   NEXT_PUBLIC_SITE_URL="http://localhost:3000"
   ```

5. Run the frontend server:
   ```bash
   npm run dev -- --port 3000
   ```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/users/register` | Register new user |
| POST | `/api/users/signin` | Sign in and get JWT token |
| GET | `/api/users/me` | Get current user info |

### Tasks (requires JWT auth)

All task endpoints require `Authorization: Bearer <token>` header.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/{user_id}/tasks` | List tasks (query: status, sort) |
| POST | `/api/{user_id}/tasks` | Create task |
| GET | `/api/{user_id}/tasks/{id}` | Get task details |
| PUT | `/api/{user_id}/tasks/{id}` | Update task |
| DELETE | `/api/{user_id}/tasks/{id}` | Delete task |
| PATCH | `/api/{user_id}/tasks/{id}/complete` | Toggle completion |

## Security Features

- **JWT Authentication**: All API endpoints require valid JWT tokens
- **User Ownership**: Users can only access their own tasks (403 if trying to access others')
- **Password Hashing**: bcrypt hashing for secure password storage
- **CORS**: Configured for frontend origin only

## Core Principles

- **User Isolation**: Users only access their own data
- **Stateless Authentication**: JWT-based secure access
- **Responsive UI**: Accessible design for all devices
- **Spec-Driven Development**: All work referenced from specs/

## Related Specifications

- Overview: [@specs/overview.md](specs/overview.md)
- Authentication: [@specs/features/authentication.md](specs/features/authentication.md)
- Task CRUD: [@specs/features/task-crud.md](specs/features/task-crud.md)
- API Endpoints: [@specs/api/rest-endpoints.md](specs/api/rest-endpoints.md)
- Database Schema: [@specs/database/schema.md](specs/database/schema.md)
- UI Components: [@specs/ui/components.md](specs/ui/components.md)
- UI Pages: [@specs/ui/pages.md](specs/ui/pages.md)
