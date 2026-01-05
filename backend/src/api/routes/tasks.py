"""Task CRUD routes with JWT authentication and ownership verification."""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import select

from ..deps.dependencies import get_current_user
from ..deps.ownership import verify_ownership
from ...models.task import Task, TaskCreate, TaskResponse, TaskUpdate

router = APIRouter(prefix="/{user_id}/tasks", tags=["tasks"])

# In-memory task storage for demo (replace with database in Phase 4)
# Key: user_id, Value: list of Task dicts
tasks_db: dict[str, list[dict]] = {}


def task_to_response(task: dict) -> TaskResponse:
    """Convert task dict to TaskResponse."""
    return TaskResponse(
        id=task["id"],
        user_id=task["user_id"],
        title=task["title"],
        description=task.get("description"),
        completed=task["completed"],
        created_at=task["created_at"],
        updated_at=task["updated_at"],
    )


@router.get("")
async def list_tasks(
    status_filter: Optional[str] = Query(None, alias="status"),
    sort: str = Query("newest", regex="^(newest|oldest)$"),
    user_id: str = Depends(verify_ownership),
):
    """List all tasks for the authenticated user.

    Args:
        user_id: The authenticated user's ID (from ownership verification).
        status_filter: Filter by task status (all/completed/pending).
        sort: Sort order (newest/oldest).

    Returns:
        List of tasks matching the criteria.
    """
    user_tasks = tasks_db.get(user_id, [])

    # Apply status filter
    if status_filter == "completed":
        user_tasks = [t for t in user_tasks if t["completed"]]
    elif status_filter == "pending":
        user_tasks = [t for t in user_tasks if not t["completed"]]

    # Apply sorting
    reverse = sort == "newest"
    user_tasks = sorted(user_tasks, key=lambda t: t["created_at"], reverse=reverse)

    return [task_to_response(t) for t in user_tasks]


@router.get("/{task_id}")
async def get_task(
    task_id: int,
    user_id: str = Depends(verify_ownership),
):
    """Get a specific task by ID.

    Args:
        task_id: The task ID.
        user_id: The authenticated user's ID.

    Returns:
        The task details.

    Raises:
        HTTPException: 404 if task not found.
    """
    user_tasks = tasks_db.get(user_id, [])
    task = next((t for t in user_tasks if t["id"] == task_id), None)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    return task_to_response(task)


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_data: TaskCreate,
    user_id: str = Depends(verify_ownership),
):
    """Create a new task.

    Args:
        task_data: The task data (title, optional description).
        user_id: The authenticated user's ID.

    Returns:
        The created task.
    """
    import uuid
    from datetime import datetime

    task_id = len(tasks_db.get(user_id, [])) + 1
    now = datetime.utcnow().isoformat()

    task = {
        "id": task_id,
        "user_id": user_id,
        "title": task_data.title,
        "description": task_data.description,
        "completed": False,
        "created_at": now,
        "updated_at": now,
    }

    if user_id not in tasks_db:
        tasks_db[user_id] = []
    tasks_db[user_id].append(task)

    return task_to_response(task)


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    task_data: TaskUpdate,
    user_id: str = Depends(verify_ownership),
):
    """Update an existing task.

    Args:
        task_id: The task ID.
        task_data: The update data.
        user_id: The authenticated user's ID.

    Returns:
        The updated task.

    Raises:
        HTTPException: 404 if task not found.
    """
    from datetime import datetime

    user_tasks = tasks_db.get(user_id, [])
    task_index = next((i for i, t in enumerate(user_tasks) if t["id"] == task_id), None)

    if task_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    task = user_tasks[task_index]

    # Update fields
    if task_data.title is not None:
        task["title"] = task_data.title
    if task_data.description is not None:
        task["description"] = task_data.description
    task["updated_at"] = datetime.utcnow().isoformat()

    user_tasks[task_index] = task
    return task_to_response(task)


@router.delete("/{task_id}", status_code=status.HTTP_200_OK)
async def delete_task(
    task_id: int,
    user_id: str = Depends(verify_ownership),
):
    """Delete a task.

    Args:
        task_id: The task ID.
        user_id: The authenticated user's ID.

    Returns:
        Success message.

    Raises:
        HTTPException: 404 if task not found.
    """
    user_tasks = tasks_db.get(user_id, [])
    task_index = next((i for i, t in enumerate(user_tasks) if t["id"] == task_id), None)

    if task_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    del user_tasks[task_index]
    return {"message": "Task deleted"}


@router.patch("/{task_id}/complete", response_model=TaskResponse)
async def toggle_complete(
    task_id: int,
    request: dict,
    user_id: str = Depends(verify_ownership),
):
    """Toggle task completion status.

    Args:
        task_id: The task ID.
        request: Request body with completed boolean.
        user_id: The authenticated user's ID.

    Returns:
        The updated task.

    Raises:
        HTTPException: 404 if task not found.
    """
    from datetime import datetime

    completed = request.get("completed")
    if completed is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="completed field is required",
        )

    user_tasks = tasks_db.get(user_id, [])
    task_index = next((i for i, t in enumerate(user_tasks) if t["id"] == task_id), None)

    if task_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    task = user_tasks[task_index]
    task["completed"] = completed
    task["updated_at"] = datetime.utcnow().isoformat()

    user_tasks[task_index] = task
    return task_to_response(task)
