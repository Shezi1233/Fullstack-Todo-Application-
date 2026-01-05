# Data Model: Phase II Full-Stack Todo App

## Entity Overview

| Entity | Description | Managed By |
|--------|-------------|------------|
| User | Authentication entity | Better Auth |
| Task | User's todo items | Application |

---

## User Entity

**Note**: Better Auth manages the User entity. The schema includes:

| Field | Type | Constraints |
|-------|------|-------------|
| id | string | Primary Key (UUID) |
| email | string | Unique, indexed |
| name | string | Optional |
| created_at | timestamp | Auto-populated |

**Access Pattern**: Users are created/managed through Better Auth's sign-up flow.

---

## Task Entity

### Model Definition

```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional
from pydantic import field_validator

class Task(SQLModel, table=True):
    """User's todo task entity"""
    id: int | None = Field(default=None, primary_key=True, autoincrement=True)
    user_id: str = Field(foreign_key="user.id", index=True, description="Owner's user ID")
    title: str = Field(min_length=1, max_length=200, description="Task title (required)")
    description: str | None = Field(default=None, max_length=1000, description="Optional task details")
    completed: bool = Field(default=False, description="Completion status")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="Last update timestamp")

    # Relationships
    # user: "User" = Relationship(back_populates="tasks")  # If User model exposed
```

### Field Validation Rules

| Field | Validation | Error Message |
|-------|------------|---------------|
| title | 1-200 characters | "Title must be between 1 and 200 characters" |
| title | Required | "Title is required" |
| description | Max 1000 characters | "Description cannot exceed 1000 characters" |
| description | Optional | - |
| completed | Boolean default: false | - |

### Database Indexes

```sql
-- Index for user ownership queries
CREATE INDEX idx_tasks_user_id ON tasks(user_id);

-- Index for filtering by completion status
CREATE INDEX idx_tasks_completed ON tasks(completed);

-- Composite index for common query pattern
CREATE INDEX idx_tasks_user_completed ON tasks(user_id, completed);
```

---

## API Request/Response Types

### Task Create Request

```typescript
interface CreateTaskRequest {
  title: string;      // required, 1-200 chars
  description?: string; // optional, max 1000 chars
}
```

### Task Update Request

```typescript
interface UpdateTaskRequest {
  title?: string;       // optional, 1-200 chars
  description?: string; // optional, max 1000 chars
  completed?: boolean;  // optional
}
```

### Task Response

```typescript
interface TaskResponse {
  id: number;
  user_id: string;
  title: string;
  description: string | null;
  completed: boolean;
  created_at: string;  // ISO datetime
  updated_at: string;  // ISO datetime
}
```

### List Tasks Query Params

```typescript
interface TaskListQuery {
  status: 'all' | 'pending' | 'completed';
  sort: 'created' | 'title';
}
```

---

## Entity Relationships

```
User (1) ───< (N) Task
  |
  └── can create multiple tasks
  └── can view, update, delete only own tasks
```

---

## Related Specifications

- Database Schema: [@specs/database/schema.md](../../database/schema.md)
- API Endpoints: [@specs/api/rest-endpoints.md](../../api/rest-endpoints.md)
- Task CRUD Feature: [@specs/features/task-crud.md](../../features/task-crud.md)
