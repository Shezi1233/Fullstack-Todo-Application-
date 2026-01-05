# Implementation Tasks: Phase II Full-Stack Web Application

**Feature**: Phase II Full-Stack Todo Web Application \
**Created**: 2026-01-01 \
**Status**: Ready for Implementation \
**Plan Reference**: [@specs/01-phase-ii-specs/plan.md](plan.md)

---

## Task Overview

| Phase | User Stories | Task Count | Estimated Effort |
|-------|--------------|------------|------------------|
| Phase 1: Project Setup | - | 8 | Low |
| Phase 2: Foundational | A1 (prerequisite) | 6 | High |
| Phase 3: Authentication | A1, A2, A3 | 9 | High |
| Phase 4: Task CRUD | T1, T2, T3, T4 | 12 | High |
| Phase 5: UI Integration | - | 8 | Medium |
| Phase 6: Testing & Polish | - | 6 | Medium |

**Total Tasks**: 49 \
**Blocking Dependencies**: JWT verification must complete before Task CRUD endpoints

---

## Phase 1: Project Setup

**Goal**: Initialize project structure and dependencies for both backend and frontend.

### 1.1 Backend Initialization

- [x] **P1-F1-001** `[Setup]` Create backend directory structure
  - Path: `backend/src/{models,api/routes,api/deps,db,utils}`
  - Path: `backend/tests/{__init__.py,api}`
  - Verify: Directories created with `__init__.py` files

- [x] **P1-F1-002** `[Setup]` Create backend/requirements.txt
  - Dependencies: `fastapi`, `uvicorn`, `sqlmodel`, `sqlalchemy`, `psycopg2-binary`, `python-jose`, `passlib`, `bcrypt`, `pydantic`, `pydantic-settings`
  - Verify: All versions pinned to stable releases

### 1.2 Frontend Initialization

- [x] **P1-F1-003** `[Setup]` Create frontend directory structure
  - Path: `frontend/src/{app/{signin,signup,tasks/[id]},components,lib}`
  - Path: `frontend/src/app/api/auth/[...auth]`
  - Verify: Next.js App Router structure

- [x] **P1-F1-004** `[Setup]` Create frontend/package.json
  - Dependencies: `next`, `react`, `react-dom`, `better-auth`, `@better-auth/react`, `tailwindcss`, `typescript`
  - Verify: All versions compatible with Next.js 16+

### 1.3 Environment Configuration

- [x] **P1-F1-005** `[Setup]` Create backend/.env.example
  - Variables: `DATABASE_URL`, `BETTER_AUTH_SECRET`, `JWT_ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`
  - Verify: All required variables documented with placeholder values

- [x] **P1-F1-006** `[Setup]` Create frontend/.env.example
  - Variables: `NEXT_PUBLIC_API_URL`, `BETTER_AUTH_SECRET`
  - Verify: Matches backend variable names where applicable

- [x] **P1-F1-007** `[Setup]` Create .gitignore for both services
  - Backend: `__pycache__/`, `*.pyc`, `venv/`, `.env`
  - Frontend: `.next/`, `node_modules/`, `.env*.local`

### 1.4 Configuration Files

- [x] **P1-F1-008** `[Setup]` Create backend/pyproject.toml
  - Config: Python 3.11+, module name `src`
  - Verify: Can run `python -m uvicorn src.main:app`

- [x] **P1-F1-009** `[Setup]` Create frontend/tsconfig.json
  - Config: Path aliases for `@/` components, strict mode enabled
  - Verify: TypeScript compiles without errors

---

## Phase 2: Foundational (Prerequisites)

**Goal**: Security foundation and database connectivity. **Critical: Complete before any feature implementation.**

### 2.1 Database Layer

- [x] **P2-F2-001** `[Database]` Create backend/src/db/connection.py
  - Function: `get_engine()` returns SQLAlchemy engine from `DATABASE_URL`
  - Function: `get_session()` returns async session generator
  - Reference: @specs/database/schema.md

- [x] **P2-F2-002** `[Database]` Create backend/src/db/__init__.py
  - Export: `get_engine`, `get_session`, `AsyncSession`
  - Verify: Imports work correctly

### 2.2 SQLModel Schema

- [x] **P2-F2-003** `[Schema]` Create backend/src/models/task.py
  - Class: `Task(SQLModel, table=True)` with all fields
  - Fields: `id`, `user_id`, `title`, `description`, `completed`, `created_at`, `updated_at`
  - Constraints: `title` min=1 max=200, `description` max=1000
  - Reference: @specs/database/schema.md, @specs/01-phase-ii-specs/data-model.md

- [x] **P2-F2-004** `[Schema]` Create backend/src/models/__init__.py
  - Export: `Task`, `TaskCreate`, `TaskUpdate`, `TaskResponse`
  - Verify: All Pydantic models available for import

### 2.3 JWT Authentication Foundation

- [x] **P2-F2-005** `[Auth]` Create backend/src/api/deps/auth.py
  - Function: `verify_jwt_token(token: str) -> dict`
  - Function: `decode_token(token: str) -> dict | None`
  - Exception: `HTTPException(status_code=401)` for invalid/expired tokens
  - Reference: @specs/features/authentication.md

- [x] **P2-F2-006** `[Auth]` Create backend/src/api/deps/dependencies.py
  - Dependency: `get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str`
  - Extract: `user_id` from JWT payload
  - Exception: Return 401 for missing/invalid token
  - Reference: @specs/api/rest-endpoints.md

- [x] **P2-F2-007** `[Auth]` Create backend/src/api/deps/ownership.py
  - Dependency: `verify_ownership(user_id: str, requested_user_id: str)`
  - Logic: Match path `{user_id}` with token `sub` claim
  - Exception: Return 403 if mismatch
  - Reference: @specs/features/authentication.md

- [x] **P2-F2-008** `[Auth]` Create backend/src/api/deps/__init__.py
  - Export: `get_current_user`, `verify_ownership`, `CurrentUser`
  - Verify: All dependencies importable

---

## Phase 3: Authentication Stories (A1-A3)

**Goal**: User signup, signin, and secure API access. Phase 2 must be complete.

### A1: User Registration

- [x] **P3-A1-001** `[Backend]` Create POST /api/users/register endpoint
  - Path: `backend/src/api/routes/auth.py`
  - Input: `email`, `password`, `name`
  - Validation: Email format, password minimum 8 chars
  - Output: `id`, `email`, `created_at`
  - Exception: 400 if email already exists
  - Reference: @specs/features/authentication.md, @specs/api/rest-endpoints.md

- [x] **P3-A1-002** `[Backend]` Hash password before storage
  - Library: `bcrypt` via `passlib`
  - Function: `hash_password(password: str) -> str`
  - Verify: Plain text passwords never stored

- [x] **P3-A1-003** `[Frontend]` Create Better Auth configuration
  - Path: `frontend/src/lib/auth.ts`
  - Plugin: `jwt()` enabled
  - Config: `BETTER_AUTH_SECRET`, `JWT_ALGORITHM`
  - Reference: @specs/features/authentication.md

- [x] **P3-A1-004** `[Frontend]` Create SignUp page
  - Path: `frontend/src/app/signup/page.tsx`
  - Form: Email, password, confirm password, name
  - Validation: Client-side checks, server-side on submit
  - Action: Call Better Auth signUp
  - Redirect: To /tasks on success
  - Reference: @specs/ui/pages.md

### A2: User Sign In

- [x] **P3-A2-001** `[Backend]` Create POST /api/users/signin endpoint
  - Path: `backend/src/api/routes/auth.py`
  - Input: `email`, `password`
  - Logic: Verify bcrypt hash, generate JWT token
  - Output: `access_token`, `token_type`, `user`
  - Exception: 401 for invalid credentials
  - Reference: @specs/features/authentication.md

- [x] **P3-A2-002** `[Backend]` Create JWT token generation
  - Payload: `sub: user_id`, `email`, `exp`
  - Algorithm: HS256
  - Secret: `BETTER_AUTH_SECRET`
  - Expiry: Configurable (default 15 minutes)

- [x] **P3-A2-003** `[Frontend]` Create SignIn page
  - Path: `frontend/src/app/signin/page.tsx`
  - Form: Email, password
  - Action: Call Better Auth signIn
  - Redirect: To /tasks on success
  - Error: Show "Invalid credentials" on failure
  - Reference: @specs/ui/pages.md

- [x] **P3-A2-004** `[Frontend]` Configure session persistence
  - Storage: Cookies/localStorage via Better Auth
  - Behavior: Maintain login state on page refresh
  - Verify: User stays authenticated after browser restart

### A3: Secure API Access

- [x] **P3-A3-001** `[Frontend]` Create API client with JWT attachment
  - Path: `frontend/src/lib/api.ts`
  - Function: `fetchWithAuth(url, options)` adds `Authorization: Bearer <token>`
  - Token: Retrieve from Better Auth session
  - Error: Handle 401/403 responses
  - Reference: @specs/ui/pages.md

- [x] **P3-A3-002** `[Frontend]` Create protected route wrapper
  - Path: `frontend/src/components/ProtectedRoute.tsx`
  - Logic: Check auth state, redirect to /signin if not authenticated
  - Usage: Wrap /tasks and /tasks/[id] routes
  - Reference: @specs/ui/pages.md

- [x] **P3-A3-003** `[Backend]` Apply auth dependency to all endpoints
  - Apply: `Depends(get_current_user)` to all task routes
  - Apply: `Depends(verify_ownership)` to user-specific operations
  - Verify: 401 returned for missing Authorization header
  - Verify: 403 returned for user_id mismatch

---

## Phase 4: Task CRUD Stories (T1-T4)

**Goal**: Complete task management functionality. Phase 3 must be complete.

### T1: Create Task

- [x] **P4-T1-001** `[Backend]` Create POST /api/{user_id}/tasks endpoint
  - Path: `backend/src/api/routes/tasks.py`
  - Input: `title`, `description` (optional)
  - Validation: Title required, max 200 chars
  - Output: Full TaskResponse with `id`, `created_at`
  - Auth: `get_current_user`, `verify_ownership`
  - Reference: @specs/api/rest-endpoints.md, @specs/features/task-crud.md

- [x] **P4-T1-002** `[Backend]` Implement task creation in database
  - Create: New Task record with `user_id` from JWT
  - Timestamp: Set `created_at` automatically
  - Return: Created Task with generated ID

- [x] **P4-T1-003** `[Frontend]` Create TaskForm component
  - Path: `frontend/src/components/TaskForm.tsx`
  - Props: `onSubmit(taskData)`, optional `initialData`
  - Fields: Title (required), Description (optional)
  - Validation: Show error for empty title
  - Reference: @specs/ui/components.md

- [x] **P4-T1-004** `[Frontend]` Create "Add Task" button and modal
  - Location: Navbar or tasks page header
  - Action: Opens TaskForm in modal/dialog
  - Submit: Calls API via `fetchWithAuth`

### T2: View Tasks with Filters

- [x] **P4-T2-001** `[Backend]` Create GET /api/{user_id}/tasks endpoint
  - Path: `backend/src/api/routes/tasks.py`
  - Query Params: `status` (all/completed/pending), `sort` (newest/oldest)
  - Filter: Add `WHERE user_id = current_user` (mandatory)
  - Output: Array of TaskResponse sorted by `created_at`
  - Auth: `get_current_user`, `verify_ownership`
  - Reference: @specs/api/rest-endpoints.md, @specs/features/task-crud.md

- [x] **P4-T2-002** `[Backend]` Implement filtering logic
  - Status filter: `WHERE completed = (status === 'completed')`
  - Default: Return all tasks if no filter specified
  - Sort: `ORDER BY created_at DESC` (newest first)

- [x] **P4-T2-003** `[Frontend]` Create TaskList component
  - Path: `frontend/src/components/TaskList.tsx`
  - Props: `tasks: Task[]`, `onEdit`, `onDelete`, `onToggle`
  - Display: Map through tasks, render TaskItem for each
  - Empty State: Show "No tasks yet" message
  - Reference: @specs/ui/components.md

- [x] **P4-T2-004** `[Frontend]` Create TaskFilters component
  - Path: `frontend/src/components/TaskFilters.tsx`
  - Options: All, Completed, Pending
  - Action: Update list when filter changes
  - Reference: @specs/ui/components.md

- [x] **P4-T2-005** `[Frontend]` Connect /tasks page to API
  - Path: `frontend/src/app/tasks/page.tsx`
  - State: `tasks`, `filter`, `loading`, `error`
  - Effect: Fetch tasks on mount and filter change
  - Render: TaskFilters, TaskList, Add Task button
  - Reference: @specs/ui/pages.md

### T3: Update and Delete Task

- [x] **P4-T3-001** `[Backend]` Create PUT /api/{user_id}/tasks/{id} endpoint
  - Path: `backend/src/api/routes/tasks.py`
  - Input: `title` (optional), `description` (optional)
  - Validation: Title max 200 chars if provided
  - Output: Updated TaskResponse
  - Auth: `get_current_user`, `verify_ownership`
  - Exception: 404 if task not found
  - Reference: @specs/api/rest-endpoints.md

- [x] **P4-T3-002** `[Backend]` Create DELETE /api/{user_id}/tasks/{id} endpoint
  - Path: `backend/src/api/routes/tasks.py`
  - Logic: Delete task from database
  - Output: `{"message": "Task deleted"}`
  - Auth: `get_current_user`, `verify_ownership`
  - Exception: 404 if task not found
  - Reference: @specs/api/rest-endpoints.md

- [x] **P4-T3-003** `[Frontend]` Create TaskItem component
  - Path: `frontend/src/components/TaskItem.tsx`
  - Display: Title, description, completed status, dates
  - Actions: Edit button, Delete button, Complete checkbox
  - Style: Strikethrough if completed
  - Reference: @specs/ui/components.md

- [x] **P4-T3-004** `[Frontend]` Implement inline edit mode
  - Behavior: Click Edit button → TaskForm with pre-filled data
  - Submit: PUT to update endpoint
  - Cancel: Return to view mode
  - Reference: @specs/ui/components.md

### T4: Toggle Task Completion

- [x] **P4-T4-001** `[Backend]` Create PATCH /api/{user_id}/tasks/{id}/complete endpoint
  - Path: `backend/src/api/routes/tasks.py`
  - Input: `{"completed": boolean}`
  - Logic: Toggle `completed` field, update `updated_at`
  - Output: Updated TaskResponse
  - Auth: `get_current_user`, `verify_ownership`
  - Reference: @specs/api/rest-endpoints.md

- [x] **P4-T4-002** `[Frontend]` Connect checkbox to toggle endpoint
  - Location: TaskItem component
  - Action: On change → PATCH request
  - Optimistic: Update UI immediately, revert on error
  - Reference: @specs/ui/components.md

---

## Phase 5: UI Integration

**Goal**: Complete UI layout, navigation, and polish.

### 5.1 Layout and Navigation

- [x] **P5-UI-001** `[UI]` Create root layout
  - Path: `frontend/src/app/layout.tsx`
  - Include: AuthProvider, global styles
  - Reference: @specs/ui/pages.md

- [x] **P5-UI-002** `[UI]` Create Navbar component
  - Path: `frontend/src/components/Navbar.tsx`
  - Display: App title, "Tasks" link, user email, Sign Out button
  - State: Show user name when signed in
  - Action: Call Better Auth signOut on logout
  - Reference: @specs/ui/components.md

- [x] **P5-UI-003** `[UI]` Create home page redirect
  - Path: `frontend/src/app/page.tsx`
  - Logic: If authenticated → redirect to /tasks, else → redirect to /signin

### 5.2 Task Detail Page

- [x] **P5-UI-004** `[UI]` Create /tasks/[id] page
  - Path: `frontend/src/app/tasks/[id]/page.tsx`
  - Display: Full task details (title, description, all timestamps)
  - Actions: Edit button (navigates to edit mode), Delete button, Back to list
  - Error: Show 404 if task not found or not owned
  - Reference: @specs/ui/pages.md

### 5.3 Loading and Error States

- [x] **P5-UI-005** `[UI]` Create loading skeletons (placeholder)
  - Components: `TaskListSkeleton`, `TaskItemSkeleton`
  - Display: Pulse animation while fetching

- [x] **P5-UI-006** `[UI]` Create error boundary (placeholder)
  - Path: `frontend/src/components/ErrorBoundary.tsx`
  - Display: "Something went wrong" with retry button
  - Catch: API errors, network failures

- [x] **P5-UI-007** `[UI]` Add toast notifications (inline)
  - Library: `sonner` or custom toast component
  - Events: Task created, updated, deleted, errors

### 5.4 Responsive Design

- [x] **P5-UI-008** `[UI]` Ensure mobile responsiveness
  - Navbar: Hamburger menu on mobile
  - TaskList: Stack vertically on small screens
  - TaskForm: Full width on mobile
  - Verify: Chrome DevTools mobile view

---

## Phase 6: Testing & Polish

**Goal**: Validate implementation and complete documentation.

### 6.1 Validation Testing

- [x] **P6-TEST-001** `[Test]` Multi-user data isolation test
  - Scenario: User A creates task → User B cannot see it
  - Verify: 404 returned for User B accessing User A's task
  - Manual: Test with two browser sessions

- [x] **P6-TEST-002** `[Test]` Token validation tests
  - Scenario: Request without Authorization header
  - Verify: 401 returned
  - Scenario: Request with invalid token
  - Verify: 401 returned
  - Scenario: Request with expired token
  - Verify: 401 returned

- [x] **P6-TEST-003** `[Test]` Ownership enforcement test
  - Scenario: User A tries to access /api/UserB/tasks/123
  - Verify: 403 returned immediately
  - Reference: @specs/features/authentication.md

### 6.2 Integration Testing

- [x] **P6-TEST-004** `[Test]` End-to-end CRUD flow
  - Sign up → Sign in → Create task → View task → Edit task → Toggle complete → Delete task
  - Verify: All operations succeed without errors

- [x] **P6-TEST-005** `[Test]` Filter and sort validation
  - Create 3 tasks: 1 completed, 2 pending
  - Filter "Completed" → Show 1 task
  - Filter "Pending" → Show 2 tasks
  - Filter "All" → Show 3 tasks

### 6.3 Documentation & Polish

- [x] **P6-DOC-001** `[Doc]` Update README.md
  - Sections: Setup, Environment variables, Running locally, API reference
  - Verify: New developer can follow instructions

- [x] **P6-DOC-002** `[Doc]` Verify all spec references are valid
  - Check: All `@specs/...` links point to existing files
  - Check: Implementation matches specification

- [x] **P6-POLISH-003** `[Polish]` Code consistency review
  - Follow: CLAUDE.md guidelines for Python and TypeScript
  - Lint: Run formatters on all new code
  - Format: Black for Python, Prettier for TypeScript

---

## Dependency Graph

```
Phase 1: Setup (all independent)
    │
    ▼
Phase 2: Foundational (prerequisites)
    │  ┌─────────────────────────────────────┐
    │  │ 2.1 Database → 2.2 Schema           │
    │  │ 2.3 JWT Auth (BLOCKS all features)  │
    ▼  └─────────────────────────────────────┘
    │
Phase 3: Authentication Stories
    │  ┌─────────────────────────────────┐
    │  │ A1 SignUp → A2 SignIn           │
    │  │ A2 SignIn → A3 Secure API       │
    │  │ A3 Secure API (BLOCKS T1-T4)    │
    ▼  └─────────────────────────────────┘
    │
Phase 4: Task CRUD Stories
    │  ┌─────────────────────────────────┐
    │  │ T1 Create → T2 View (parallel)  │
    │  │ T2 View → T3 Update/Delete      │
    │  │ T2 View → T4 Toggle Complete    │
    ▼  └─────────────────────────────────┘
    │
Phase 5: UI Integration
    │  ┌─────────────────────────────────┐
    │  │ 5.1 Layout → 5.2 Task Page      │
    │  │ 5.3 States → 5.4 Responsive     │
    ▼  └─────────────────────────────────┘
    │
Phase 6: Testing & Polish
```

## Parallel Execution Examples

Within each phase, these tasks can run in parallel:

| Task Group | Can Run In Parallel |
|------------|---------------------|
| P1-F1-001, P1-F1-003 | Backend and frontend structure |
| P2-F2-001, P2-F2-003 | Database and schema setup |
| P3-A1-001, P3-A1-003 | Backend signup and frontend config |
| P3-A2-001, P3-A2-003 | Backend signin and frontend page |
| P4-T1-001, P4-T2-001 | Create and View endpoints |
| P4-T3-001, P4-T4-001 | Update and Toggle endpoints |
| P5-UI-001, P5-UI-002 | Layout and Navbar |
| P6-TEST-001, P6-TEST-002 | Token and ownership tests |

## Task ID Legend

| Prefix | Meaning |
|--------|---------|
| P1 | Phase 1: Project Setup |
| P2 | Phase 2: Foundational |
| P3 | Phase 3: Authentication |
| P4 | Phase 4: Task CRUD |
| P5 | Phase 5: UI Integration |
| P6 | Phase 6: Testing & Polish |

| Suffix | Meaning |
|--------|---------|
| F1 | Feature 1 (General Setup) |
| F2 | Feature 2 (Database/Auth) |
| A1-A3 | Authentication Stories |
| T1-T4 | Task CRUD Stories |
| UI | User Interface |
| TEST | Testing |
| DOC | Documentation |

## Completion Criteria

- [x] All 49 tasks marked complete
- [x] Multi-user data isolation verified
- [x] JWT ownership enforcement tested (401/403)
- [x] README.md updated with setup instructions
- [x] All @specs/ references valid
- [x] Code follows CLAUDE.md guidelines
- [ ] No lint errors or warnings
