# Quickstart Guide: Phase II Full-Stack Todo App

## Prerequisites

- Python 3.11+ and Node.js 18+ installed
- Neon PostgreSQL account and database created
- Git configured

## Installation

### 1. Clone and Setup

```bash
git clone <repository-url>
cd todo-app
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: .\venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your Neon DATABASE_URL and BETTER_AUTH_SECRET
```

**Requirements.txt**:
```txt
fastapi==0.109.0
uvicorn[standard]==0.27.0
sqlmodel==0.0.14
psycopg2-binary==2.9.9
python-jose[cryptography]==3.3.0
pydantic==2.5.3
pydantic-settings==2.1.0
pytest==7.4.4
pytest-asyncio==0.23.3
httpx==0.26.0
```

**`.env.example`**:
```env
# Neon PostgreSQL connection
DATABASE_URL="postgresql://username:password@ep-xxx.us-east-1.aws.neon.tech/neondb"

# JWT secret (must match frontend)
BETTER_AUTH_SECRET="your-32-character-minimum-secret-key"

# API settings
API_HOST="0.0.0.0"
API_PORT=8000
```

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install
# or: pnpm install

# Create .env.local
cp .env.example .env.local
# Edit .env.local with your BETTER_AUTH_SECRET
```

**`.env.example`** (frontend):
```env
# API URL (backend)
NEXT_PUBLIC_API_URL="http://localhost:8000"

# JWT secret (must match backend)
BETTER_AUTH_SECRET="your-32-character-minimum-secret-key"
```

## Running the Application

### Start Backend

```bash
cd backend
source venv/bin/activate
uvicorn src.main:app --reload --port 8000
```

API available at: http://localhost:8000
API docs at: http://localhost:8000/docs

### Start Frontend

```bash
cd frontend
npm run dev
```

App available at: http://localhost:3000

### Verify Installation

1. Open http://localhost:3000
2. Click "Sign Up" to create an account
3. Create your first task
4. Verify task appears in the list
5. Test completing/deleting the task

## Project Structure

```
todo-app/
├── backend/
│   ├── src/
│   │   ├── main.py          # FastAPI app entry point
│   │   ├── db/
│   │   │   ├── __init__.py
│   │   │   └── connection.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── task.py
│   │   └── api/
│   │       ├── __init__.py
│   │       ├── deps.py      # JWT auth dependency
│   │       └── routes/
│   │           ├── __init__.py
│   │           └── tasks.py
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   └── lib/
│   └── package.json
├── specs/
└── .env.example
```

## Common Commands

```bash
# Backend tests
cd backend
pytest -v

# Backend type checking
mypy src/

# Frontend tests
cd frontend
npm test

# Frontend linting
npm run lint

# Format code
# Backend
black src/ tests/
# Frontend
npm run format
```

## Troubleshooting

### Database Connection Failed

1. Verify `DATABASE_URL` is correct in `.env`
2. Check Neon dashboard for connection issues
3. Ensure IP is allowlisted in Neon settings

### JWT Verification Fails

1. Confirm `BETTER_AUTH_SECRET` matches in both `.env` and `.env.local`
2. Check token hasn't expired
3. Verify Authorization header format: `Bearer <token>`

### CORS Errors

Ensure FastAPI is configured to allow Next.js origin:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Related Documentation

- Plan: [@specs/01-phase-ii-specs/plan.md](plan.md)
- Data Model: [@specs/01-phase-ii-specs/data-model.md](data-model.md)
- API Contracts: [@specs/01-phase-ii-specs/contracts/openapi.yaml](contracts/openapi.yaml)
