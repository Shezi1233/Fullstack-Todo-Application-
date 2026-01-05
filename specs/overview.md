# Todo Application – Phase II

## Vision

A modern, secure, multi-user todo web application with clean UI, persistent storage, and strict data isolation.

## Phase Status

| Phase | Status | Description |
|-------|--------|-------------|
| Phase I | Complete | Console CRUD application |
| Phase II | Current | Full-Stack Web + Authentication |
| Phase III | Planned | AI Chatbot integration |

## Technology Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 16+ (App Router), TypeScript, Tailwind CSS |
| Backend | FastAPI (Python) |
| Database | Neon Serverless PostgreSQL |
| ORM | SQLModel |
| Auth | Better Auth with JWT tokens |

## Core Principles

- **User Isolation**: Users only access their own data
- **Stateless Authentication**: JWT-based secure access
- **Responsive UI**: Accessible design for all devices
- **Spec-Driven Development**: All work referenced from `@specs/...`

## Related Specifications

- Authentication: [@specs/features/authentication.md](features/authentication.md)
- Task CRUD: [@specs/features/task-crud.md](features/task-crud.md)
- API Endpoints: [@specs/api/rest-endpoints.md](api/rest-endpoints.md)
- Database Schema: [@specs/database/schema.md](database/schema.md)
- UI Components: [@specs/ui/components.md](ui/components.md)
- UI Pages: [@specs/ui/pages.md](ui/pages.md)
