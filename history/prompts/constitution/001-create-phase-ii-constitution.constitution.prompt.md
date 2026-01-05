---
id: 001
title: create phase ii constitution
stage: constitution
date: 2026-01-01
surface: agent
model: sonnet-4.5
feature: none
branch: master
user: Shahzad Ahmed
command: /sp.constitution
labels: ["constitution", "authentication", "security", "tdd"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests: []
---

## Prompt

/workspace/sp.constitution
- Phase II: Full-Stack Multi-User Todo Web Application

## Project Goal
Phase I console app ko transform karo ek modern, multi-user, full-stack web application mein with persistent storage using Neon Serverless PostgreSQL. Implement all 5 basic level features (task CRUD + toggle complete) as a secure web app with user authentication.

## Current Phase
Phase II: Full-Stack Web Application (Basic Level Functionality)
- Phase I (console app with task-crud) already completed
- Ab web version banani hai with authentication aur persistent database

## Technology Stack
- **Frontend**: Next.js 16+ (App Router), TypeScript, Tailwind CSS
- **Backend**: Python FastAPI
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL (DATABASE_URL env var se connect)
- **Authentication**: Better Auth (Next.js mein) with JWT plugin enabled
- **Monorepo Structure**: Spec-Kit Plus compatible (specs folder organized)

## Core Requirements

### 1. Authentication & Security
- Better Auth configure karo JWT tokens issue karne ke liye (JWT plugin enable)
- Shared secret key: BETTER_AUTH_SECRET environment variable (frontend aur backend dono mein same)
- Login/signup ke baad JWT token issue ho aur frontend mein store ho
- Har API request mein Authorization: Bearer <token> header attach ho
- Backend mein JWT verification middleware add karo jo:
  - Token verify kare
  - user_id extract kare
  - URL mein {user_id} ko decoded token ke user_id se match kare
  - Mismatch ya invalid token pe 401/403 return kare
- Har operation mein strict user ownership enforce karo - user sirf apne tasks dekh/sakde/modify kare

### 2. REST API Endpoints (FastAPI Backend)
Base path: /api/{user_id}/tasks
All endpoints require valid JWT aur user_id matching

- GET    /api/{user_id}/tasks              → List user's tasks (query params: status=all/pending/completed, sort=created/title)
- POST   /api/{user_id}/tasks              → Create new task (body: title required, description optional)
- GET    /api/{user_id}/tasks/{id}         → Get single task details
- PUT    /api/{user_id}/tasks/{id}         → Update task (title, description, completed)
- DELETE /api/{user_id}/tasks/{id}         → Delete task
- PATCH  /api/{user_id}/tasks/{id}/complete → Toggle completed status

### 3. Database Schema (SQLModel)
- users table → Better Auth manage karega (id: str PK, email, name, created_at)
- tasks table:
  - id: int PK
  - user_id: str (FK → users.id)
  - title: str (required, 1-200 chars)
  - description: text (optional, max 1000 chars)
  - completed: bool (default: false)
  - created_at: timestamp
  - updated_at: timestamp
- Indexes: tasks.user_id aur tasks.completed pe

### 4. Frontend (Next.js App Router)
- Responsive UI Tailwind CSS se
- Pages:
  - /signin → Login form
  - /signup → Signup form
  - / → Home (redirect to /tasks if logged in)
  - /tasks → Task list with filters, sort, create button
  - /tasks/[id] → View/edit single task
- Components:
  - TaskList, TaskCard/Item, TaskForm (create/edit), Auth forms
  - Navbar with login/logout status
- API client (/lib/api.ts) banayo jo automatically JWT header attach kare

### 5. Task Features
- Create task: title mandatory, description optional
- List tasks: only current user's, with status filter aur sort
- Update/delete/toggle: only owner's tasks
- UI mein real-time feel (optimistic updates optional, but loading states mandatory)

## Implementation Guidelines
- Sabse pehle relevant specs padho (@specs/features/task-crud.md, @specs/features/authentication.md, @specs/api/rest-endpoints.md, @specs/database/schema.md)
- Backend mein JWT dependency/middleware implement karo pehle
- Phir task routes update karo user filtering ke saath
- Frontend mein Better Auth setup karo with JWT
- API client banayo jo token attach kare
- UI components aur pages banate time Tailwind use karo, responsive rakho
- Existing Phase I logic reuse karo jitna possible ho (task validation, etc.)

## Success Criteria
- User signup → login → create task → refresh → task dikhe
- Do alag users banake test karo → ek dusre ke tasks na dikhein
- Invalid token ya wrong user_id → 401/403 error
- All CRUD operations work with proper ownership

Implement this constitution step by step using the specs in /specs folder.

## Response snapshot

Created project constitution at `.specify/memory/constitution.md` with 6 core principles:
1. Security-First Authentication (JWT with Better Auth)
2. Strict User Ownership Enforcement
3. RESTful API Design
4. Type Safety Throughout
5. Responsive User Experience
6. Test-Driven Development (NON-NEGOTIABLE)

Also included Technology Stack and Development Workflow sections. Version: 1.0.0

## Outcome

- ✅ Impact: Constitution established for Phase II full-stack todo web app
- 📁 Files: .specify/memory/constitution.md created
- 🔁 Next prompts: Run /sp.specify to create feature specifications
- 🧠 Reflection: Used template structure and user requirements to define clear, enforceable principles

## Evaluation notes (flywheel)

- Failure modes observed: N/A
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
