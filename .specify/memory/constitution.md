<!--
SYNC IMPACT REPORT
==================
Version change: N/A → 1.0.0 (Initial creation)

Modified principles: N/A (first version)
Added sections: All 6 principles + 2 additional sections
Removed sections: None

Templates requiring updates:
- .specify/templates/plan-template.md ✅ No changes needed
- .specify/templates/spec-template.md ✅ No changes needed
- .specify/templates/tasks-template.md ✅ No changes needed
- .specify/templates/phr-template.prompt.md ✅ No changes needed

Follow-up TODOs: None
-->

# TodoApp Constitution

## Core Principles

### I. Security-First Authentication
All authentication MUST use Better Auth with JWT plugin enabled. JWT tokens MUST be issued on login/signup and stored securely on the frontend. Every API request MUST include the Authorization: Bearer <token> header. The backend MUST verify JWT tokens on every request and reject invalid or expired tokens with 401/403 responses. The BETTER_AUTH_SECRET environment variable MUST be shared between frontend and backend.

**Rationale**: Security is non-negotiable for multi-user applications. JWT provides stateless authentication that scales horizontally and integrates well with both Next.js and FastAPI.

### II. Strict User Ownership Enforcement
Every API endpoint MUST enforce user ownership. The user_id in the URL path MUST match the user_id decoded from the JWT token. Users MUST only be able to view, create, modify, or delete their own tasks. Any attempt to access another user's tasks MUST result in a 401/403 error.

**Rationale**: Data isolation between users is fundamental. Without strict enforcement, users could accidentally or maliciously access each other's private data.

### III. RESTful API Design
All API endpoints MUST follow REST conventions. Base path MUST be /api/{user_id}/tasks with appropriate HTTP methods (GET, POST, PUT, PATCH, DELETE). Query parameters MUST support filtering (status) and sorting (sort). Responses MUST use consistent JSON formats with appropriate HTTP status codes.

**Rationale**: REST provides a predictable, standardized interface that integrates well with frontend frameworks and makes API documentation clearer.

### IV. Type Safety Throughout
Both frontend and backend MUST use TypeScript. Database models MUST use SQLModel for type-safe database operations. API request/response types MUST be defined and shared where possible. Any any or loose typing MUST be avoided unless absolutely necessary.

**Rationale**: Type safety catches bugs at compile time, improves IDE support, and serves as documentation for the codebase.

### V. High-Contrast Premium UI/UX
The application MUST use a bold, high-contrast visual identity:
- **Color Palette**: Primary accent color IS Vibrant Yellow (#FFD700); Backgrounds ARE Black (#000000) or very dark gray (#121212).
- **Typography**: Clean, sans-serif fonts (e.g., Inter) with bold weights for headings.
- **Components**: MUST use shadcn/ui components customized for the high-contrast theme.
- **Responsiveness**: ALL components MUST be fully responsive across mobile, tablet, and desktop.
- **Visual Feedback**: Smooth transitions (Framer Motion) and clear hover states MUST be implemented for all interactive elements.

**Rationale**: A strong visual identity differentiates TaskFlow, emphasizing power and simplicity. High contrast improves readability, and modern animations provide a premium "app-like" feel.

### VI. Test-Driven Development (NON-NEGOTIABLE)
Tests MUST be written before implementation where feasible. Each feature MUST have corresponding test cases covering:
- Happy path (user completes the intended action)
- Error cases (invalid inputs, unauthorized access)
- Edge cases (empty states, boundary conditions)
Tests MUST be runnable independently for each user story.

**Rationale**: Tests ensure reliability, catch regressions early, and serve as living documentation for expected behavior.

## Technology Stack

This project uses the following technologies:
- **Frontend**: Next.js 16+ (App Router), TypeScript, Tailwind CSS
- **Backend**: Python FastAPI
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL (via DATABASE_URL env var)
- **Authentication**: Better Auth with JWT plugin

**Environment Variables Required**:
- DATABASE_URL: Neon PostgreSQL connection string
- BETTER_AUTH_SECRET: Shared secret for JWT signing/verification
- (Frontend and backend must use the same BETTER_AUTH_SECRET)

## Development Workflow

### Code Quality Standards
- All code MUST be formatted (Prettier/Black) before commit
- Linting MUST pass without errors before merge
- TypeScript MUST compile without errors
- Docstrings REQUIRED for all public functions and API endpoints
- Comments MUST explain WHY, not WHAT

### Feature Implementation Flow
1. Read relevant specs from /specs folder
2. Implement backend JWT authentication first
3. Create/update database models with SQLModel
4. Build API endpoints with user ownership enforcement
5. Set up Better Auth on Next.js frontend
6. Create API client that automatically attaches JWT header
7. Build UI components with Tailwind CSS
8. Test all CRUD operations with user isolation

### Definition of Done
- All acceptance scenarios from spec.md are implemented
- Tests pass for the implemented user story
- User can complete the workflow from signup to task completion
- Code passes linting and type checking
- No unrelated files modified

## Governance

This constitution is the authoritative source for project principles. All other documentation, specs, and code MUST align with these principles.

**Amendment Process**:
1. Proposed changes MUST be documented
2. Changes MUST be reviewed for alignment with existing principles
3. Breaking changes to principles MUST increment MAJOR version
4. New principles or expanded guidance MUST increment MINOR version
5. Clarifications and typo fixes increment PATCH version

**Compliance**:
- All PRs/reviews MUST verify compliance with these principles
- Complex workarounds MUST be documented with justification
- Refer to CLAUDE.md for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
