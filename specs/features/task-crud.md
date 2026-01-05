# Feature: Task Management (Multi-User)

## User Stories

| ID  | As a logged-in user | I want to...              | So that...                     |
|-----|---------------------|---------------------------|--------------------------------|
| T1  |                     | Create a new task         | I can add new items to my list |
| T2  |                     | View all my tasks with filters | I can manage my workload effectively |
| T3  |                     | Update or delete my tasks | I can keep information current |
| T4  |                     | Mark tasks as complete    | I can track my progress        |

## Validation Rules

| Field       | Rules                          | Error Message            |
|-------------|--------------------------------|--------------------------|
| title       | Required, 1–200 characters     | "Title is required"      |
| description | Optional, max 1000 characters  | "Description too long"   |

## Filtering & Sorting (GET /tasks)

| Parameter | Values                   | Default |
|-----------|--------------------------|---------|
| status    | all, pending, completed  | all     |
| sort      | created, title           | created |

## Data Model

| Field       | Type    | Description                    |
|-------------|---------|--------------------------------|
| id          | int     | Unique task identifier         |
| user_id     | string  | Owner's user ID (FK)           |
| title       | string  | Task title (1-200 chars)       |
| description | string  | Optional details (max 1000)    |
| completed   | boolean | Completion status              |
| created_at  | datetime| Creation timestamp             |
| updated_at  | datetime| Last update timestamp          |

## Related Specifications

- API Endpoints: [@specs/api/rest-endpoints.md](../api/rest-endpoints.md)
- Database Schema: [@specs/database/schema.md](../database/schema.md)
- Authentication: [@specs/features/authentication.md](authentication.md)
