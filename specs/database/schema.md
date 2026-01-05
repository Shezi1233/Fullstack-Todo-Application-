# Database Schema

## Connection

**Environment Variable**: `DATABASE_URL`

**Format**: `postgresql://username:password@ep-xxx.us-east-1.aws.neon.tech/neondb`

## Tables

### users (Managed by Better Auth)

| Column     | Type      | Constraints       |
|------------|-----------|-------------------|
| id         | string    | Primary Key (UUID)|
| email      | string    | Unique            |
| name       | string    | Optional          |
| created_at | timestamp |                   |

### tasks

| Column      | Type      | Constraints                              |
|-------------|-----------|------------------------------------------|
| id          | int       | Primary Key, auto-increment              |
| user_id     | string    | Foreign Key → users.id, indexed          |
| title       | string    | Not null, 1-200 characters               |
| description | text      | Optional, max 1000 characters            |
| completed   | boolean   | Default: false                           |
| created_at  | timestamp | Default: current timestamp               |
| updated_at  | timestamp | Updates on modification                  |

## Indexes

| Index Name           | Columns          | Purpose                        |
|----------------------|------------------|--------------------------------|
| idx_tasks_user_id    | user_id          | Filter tasks by owner          |
| idx_tasks_completed  | completed        | Filter by completion status    |
| idx_tasks_user_completed | user_id, completed | Common query pattern       |

## SQLModel Definition

```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class Task(SQLModel, table=True):
    """User task entity with multi-user support"""
    id: Optional[int] = Field(default=None, primary_key=True, autoincrement=True)
    user_id: str = Field(foreign_key="users.id", index=True)
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(max_length=1000, default=None)
    completed: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, onupdate=datetime.utcnow)
```

## Relationships

```
User (1) ───< (N) Task
  |
  └── id → user_id (FK)
```

## Related Specifications

- Task CRUD Feature: [@specs/features/task-crud.md](../features/task-crud.md)
- REST API: [@specs/api/rest-endpoints.md](../api/rest-endpoints.md)
