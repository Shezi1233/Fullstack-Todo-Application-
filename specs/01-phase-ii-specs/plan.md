<!--
SYNC IMPACT REPORT
==================
Version change: 1.0.0 → 1.1.0 (Minor - expanded implementation roadmap)

Modified sections:
- Added detailed Phase 1-6 implementation breakdown
- Added phase deliverables table
- Added risk mitigation section
- Added execution guidelines

Removed sections: None

Templates requiring updates: N/A
-->

# Implementation Plan: Phase II Full-Stack Web Application

**Branch**: `master` | **Date**: 2026-01-01 | **Spec**: [@specs/overview.md](../../overview.md)

**Input**: Professional Implementation Roadmap from `/sp.plan` command

## Summary

Transform Phase I console-based Todo app into a secure, multi-user, full-stack web application with persistent storage, strict data isolation, and modern user experience.

## Phase Deliverables

| Deliverable | Status | Priority |
|-------------|--------|----------|
| Secure JWT-based Authentication | Pending | High |
| Multi-user Task CRUD API | Pending | High |
| Responsive Next.js Frontend | Pending | High |
| Neon PostgreSQL Integration | Pending | Medium |
| End-to-End Ownership Enforcement | Pending | Critical |

## Technical Context

**Language/Version**: Python 3.11+ (FastAPI), TypeScript 5+ (Next.js 16+) \
**Primary Dependencies**: FastAPI, SQLModel, Pydantic, Better Auth, JWT (python-jose) \
**Storage**: Neon Serverless PostgreSQL (via SQLModel) \
**Testing**: pytest (backend), Jest/Vitest (frontend) \
**Target Platform**: Web browser (responsive) \
**Project Type**: Full-stack web application (monorepo) \
**Performance Goals**: API response < 500ms, page load < 2s \
**Constraints**: JWT verification on all endpoints, user ownership enforced \
**Scale/Scope**: Single-tenant per user, supporting multiple concurrent users

## Constitution Check

*GATE: Must pass before implementation begins*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Security-First Authentication | ✅ PASS | JWT with Better Auth, shared secret |
| II. Strict User Ownership | ✅ PASS | user_id matching enforced |
| III. RESTful API Design | ✅ PASS | Standard REST conventions |
| IV. Type Safety Throughout | ✅ PASS | TypeScript + SQLModel |
| V. Responsive UX | ✅ PASS | Tailwind CSS specified |
| VI. Test-Driven Development | ✅ PASS | Tests required per story |

**Result**: All gates pass - ready for implementation

---

## Implementation Phases

### Phase 1: Security Foundation (Critical First)

**Goal**: Backend ko fully secure karo before any feature implementation.

| Step | Task Description | Reference Specs | Estimated Effort |
|------|------------------|-----------------|------------------|
| 1.1 | Implement JWT verification middleware in FastAPI | @specs/features/authentication.md | High |
| 1.2 | Create authenticated user dependency (extract & validate user_id from JWT) | @specs/api/rest-endpoints.md | High |
| 1.3 | Enforce path {user_id} matching with token user_id (return 403 on mismatch) | @specs/features/authentication.md | Critical |
| 1.4 | Configure shared BETTER_AUTH_SECRET in both frontend & backend | @specs/features/authentication.md | Medium |

### Phase 2: Data Layer & API Development

**Goal**: Secure, ownership-enforced task endpoints with full CRUD.

| Step | Task Description | Reference Specs | Dependencies |
|------|------------------|-----------------|--------------|
| 2.1 | Setup SQLModel database connection (Neon via DATABASE_URL) | @specs/database/schema.md | None |
| 2.2 | Define Task model with proper fields, indexes, and timestamps | @specs/database/schema.md | 2.1 |
| 2.3 | Implement all task endpoints with user_id filtering | @specs/api/rest-endpoints.md | Phase 1 Complete |
| 2.4 | Add query parameters support (status filter, sort) | @specs/features/task-crud.md | 2.3 |
| 2.5 | Validation & error handling (title required, length limits, 404, etc.) | @specs/features/task-crud.md | 2.3 |

### Phase 3: Frontend Authentication & Integration

**Goal**: Seamless, secure auth flow with automatic token handling.

| Step | Task Description | Reference Specs | Dependencies |
|------|------------------|-----------------|--------------|
| 3.1 | Configure Better Auth with JWT plugin enabled | @specs/features/authentication.md | None |
| 3.2 | Implement SignIn & SignUp pages with proper forms and validation | @specs/ui/pages.md | 3.1 |
| 3.3 | Create centralized API client (/lib/api.ts) with auto JWT header attachment | @specs/ui/pages.md | 3.1 |
| 3.4 | Implement protected route logic (redirect to /signin if not authenticated) | @specs/ui/pages.md | 3.3 |

### Phase 4: Core UI Development

**Goal**: Fully functional, responsive task management interface.

| Step | Task Description | Reference Specs | Dependencies |
|------|------------------|-----------------|--------------|
| 4.1 | Build root layout with Navbar (user status, logout) | @specs/ui/components.md | Phase 3 |
| 4.2 | Implement /tasks page: list, filters, sorting, create button | @specs/ui/pages.md, @specs/ui/components.md | 3.3 |
| 4.3 | Build TaskCard/TaskItem component with actions (edit, delete, toggle) | @specs/ui/components.md | 4.2 |
| 4.4 | Implement /tasks/[id] page: view + edit mode with TaskForm | @specs/ui/pages.md | 4.2 |
| 4.5 | Add loading states, error boundaries, empty states | @specs/ui/components.md | All above |

### Phase 5: Testing & Validation

| Step | Task Description | Success Criteria |
|------|------------------|------------------|
| 5.1 | Manual multi-user testing (User A vs User B data isolation) | No cross-user visibility |
| 5.2 | Test invalid/expired/no token scenarios | Proper 401/403 responses |
| 5.3 | Test all CRUD operations end-to-end | Tasks persist, update, delete correctly |
| 5.4 | Responsive testing on mobile & desktop | UI adapts correctly |

### Phase 6: Polish & Documentation

| Task | Description |
|------|-------------|
| Code consistency & cleanup | Follow CLAUDE.md guidelines in frontend/backend |
| Environment variables documentation | README update with required .env vars |
| Final spec alignment check | Ensure implementation matches all specs |

---

## Risk Mitigation

| Risk | Mitigation |
|------|------------|
| JWT secret mismatch | Use same BETTER_AUTH_SECRET in both services |
| Data leakage between users | Enforce user_id check in EVERY query/operation |
| Auth state loss on refresh | Proper session/token handling in Better Auth |

---

## Project Structure

### Documentation (this feature)

```text
specs/01-phase-ii-specs/
├── plan.md              # This file
├── research.md          # Phase 0 research findings
├── data-model.md        # Phase 1 entity designs
├── quickstart.md        # Phase 1 development guide
└── contracts/           # Phase 1 API contracts
    └── openapi.yaml
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py          # JWT verification dependency
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── tasks.py
│   ├── db/
│   │   ├── __init__.py
│   │   └── connection.py    # Neon connection
│   └── main.py
├── tests/
│   ├── __init__.py
│   └── api/
└── requirements.txt

frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx          # Home (redirect)
│   │   ├── signin/
│   │   │   └── page.tsx
│   │   ├── signup/
│   │   │   └── page.tsx
│   │   ├── tasks/
│   │   │   ├── page.tsx
│   │   │   └── [id]/
│   │   │       └── page.tsx
│   │   └── api/
│   │       └── auth/[...auth]/
│   │           └── route.ts  # Better Auth
│   ├── components/
│   │   ├── Navbar.tsx
│   │   ├── TaskList.tsx
│   │   ├── TaskItem.tsx
│   │   ├── TaskForm.tsx
│   │   ├── TaskFilters.tsx
│   │   └── AuthForm.tsx
│   └── lib/
│       └── api.ts            # API client with JWT
└── package.json

.env.example
```

**Structure Decision**: Monorepo with backend/ and frontend/ at root. Backend is Python FastAPI, frontend is Next.js App Router.

---

## Execution Guidelines

- Complete phases sequentially – do not proceed without finishing security (Phase 1)
- After each phase, manually test critical paths
- Reference specs explicitly when implementing (e.g., "Implement @specs/api/rest-endpoints.md")
- Reuse Phase I validation logic where applicable

---

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | All constitution principles followed | - |

---

## Research Findings (from Phase 0)

**JWT Verification in FastAPI**:
- Use `python-jose` for JWT decoding and verification
- Create dependency that extracts and verifies Bearer token
- Return 401 for invalid/expired tokens, 403 for ownership mismatch

**Better Auth with JWT Plugin**:
- Better Auth v1+ supports JWT plugin
- Configure with `BETTER_AUTH_SECRET` environment variable
- Token automatically managed in cookies/localStorage

**Neon Serverless PostgreSQL**:
- Connection via `DATABASE_URL` environment variable
- Use `sqlalchemy` with `psycopg2` or `asyncpg` driver
- SQLModel handles async database sessions

---

## Data Model (from Phase 1)

**Task**:
```python
class Task(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True, autoincrement=True)
    user_id: str = Field(foreign_key="users.id", index=True)
    title: str = Field(min_length=1, max_length=200)
    description: str | None = Field(max_length=1000, default=None)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, onupdate=datetime.utcnow)
```

---

## Quickstart Guide

### Prerequisites

1. Install dependencies:
   ```bash
   # Backend
   pip install fastapi uvicorn sqlmodel sqlalchemy psycopg2 python-jose passlib bcrypt

   # Frontend
   npm install next react react-dom better-auth @better-auth/react
   ```

2. Environment variables (`.env`):
   ```env
   # Backend
   DATABASE_URL="postgresql://user:pass@ep-xxx.us-east-1.aws.neon.tech/neondb"
   BETTER_AUTH_SECRET="your-32-char-minimum-secret-key"

   # Frontend (same BETTER_AUTH_SECRET)
   NEXT_PUBLIC_API_URL="http://localhost:8000"
   BETTER_AUTH_SECRET="your-32-char-minimum-secret-key"
   ```

### Development Commands

```bash
# Backend
cd backend
python -m uvicorn src.main:app --reload --port 8000

# Frontend
cd frontend
npm run dev -- --port 3000
```

---

## API Contracts Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/{user_id}/tasks | List tasks (query: status, sort) |
| POST | /api/{user_id}/tasks | Create task |
| GET | /api/{user_id}/tasks/{id} | Get task details |
| PUT | /api/{user_id}/tasks/{id} | Update task |
| DELETE | /api/{user_id}/tasks/{id} | Delete task |
| PATCH | /api/{user_id}/tasks/{id}/complete | Toggle completion |

All endpoints require `Authorization: Bearer <jwt_token>`.
