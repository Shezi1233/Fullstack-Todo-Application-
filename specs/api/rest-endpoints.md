# REST API Specification

## Base URL

```
http://localhost:8000/api/{user_id}/tasks
```

## Authentication

**Required Header**: `Authorization: Bearer <jwt_token>`

The backend verifies the JWT token and ensures the `{user_id}` in the path matches the token's `user_id`.

## Endpoints

| Method | Endpoint               | Description       | Request Body                                      | Response             |
|--------|------------------------|------------------|---------------------------------------------------|----------------------|
| GET    | /tasks                 | List tasks       | Query: `status` (all/pending/completed), `sort` (created/title) | 200: Task[]          |
| POST   | /tasks                 | Create task      | `{ title: string*, description?: string }`        | 201: Task            |
| GET    | /tasks/{id}            | Get task         | —                                                 | 200: Task / 404      |
| PUT    | /tasks/{id}            | Update task      | Partial Task fields                               | 200: Updated Task    |
| DELETE | /tasks/{id}            | Delete task      | —                                                 | 204 No Content       |
| PATCH  | /tasks/{id}/complete   | Toggle completion| —                                                 | 200: Updated Task    |

## Request Examples

### Create Task

```json
POST /api/{user_id}/tasks
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

### List Tasks with Filters

```http
GET /api/{user_id}/tasks?status=pending&sort=title
Authorization: Bearer <token>
```

## Response Format

All responses are JSON. Error responses include a `detail` field.

### Success Response (Task)

```json
{
  "id": 1,
  "user_id": "user-uuid-here",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-01-01T10:00:00Z",
  "updated_at": "2026-01-01T10:00:00Z"
}
```

### Error Response

```json
{
  "detail": "Task not found"
}
```

## HTTP Status Codes

| Code | Meaning                          |
|------|----------------------------------|
| 200  | Success                          |
| 201  | Created                          |
| 204  | No Content (deletion)            |
| 401  | Unauthorized (invalid/missing token) |
| 403  | Forbidden (user_id mismatch)     |
| 404  | Not Found                        |

## Related Specifications

- Task CRUD Feature: [@specs/features/task-crud.md](../features/task-crud.md)
- Authentication: [@specs/features/authentication.md](../features/authentication.md)
