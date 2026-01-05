# UI Pages (App Router)

## Routes

| Path           | Description                                                      |
|----------------|------------------------------------------------------------------|
| `/`            | Home page (redirect to /tasks if logged in, else welcome + links)|
| `/signin`      | Sign in page                                                     |
| `/signup`      | Sign up page                                                     |
| `/tasks`       | Main task list with filters, sort, and create button             |
| `/tasks/[id]`  | View and edit single task page                                   |
| `/tasks/new`   | Optional: dedicated create page (or use modal on /tasks)         |

## API Client

Create `/frontend/lib/api.ts` with the following functions that automatically attach JWT from Better Auth:

| Function              | Description                          |
|-----------------------|--------------------------------------|
| `getTasks(filters)`   | Fetch tasks with optional filters    |
| `createTask(data)`    | Create a new task                    |
| `getTask(id)`         | Get single task details              |
| `updateTask(id, data)`| Update task                          |
| `deleteTask(id)`      | Delete task                          |
| `toggleComplete(id)`  | Toggle task completed status         |

All functions automatically include the JWT token in the Authorization header.

## Related Specifications

- UI Components: [@specs/ui/components.md](components.md)
- REST API Endpoints: [@specs/api/rest-endpoints.md](../api/rest-endpoints.md)
