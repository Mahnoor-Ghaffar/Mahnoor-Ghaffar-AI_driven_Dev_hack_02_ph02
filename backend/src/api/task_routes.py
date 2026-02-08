from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List
import uuid

from ..database import get_session
from ..models.task import Task, TaskCreate, TaskUpdate, TaskRead
from ..models.user import User
from ..services.task_service import (
    create_task, get_tasks_by_user, get_task_by_id_and_user,
    update_task, toggle_task_completion, delete_task
)
from ..middleware.jwt_auth_middleware import JWTBearer, get_current_user_id
from fastapi import Request

router = APIRouter()


@router.get("/tasks", response_model=List[TaskRead])
def get_tasks(
    request: Request,
    session: Session = Depends(get_session)
):
    """Retrieve all tasks for authenticated user."""
    user_id = get_current_user_id(request)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized - Invalid or missing token"
        )

    try:
        user_uuid = uuid.UUID(user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    tasks = get_tasks_by_user(session, user_uuid)

    # Convert to TaskRead objects
    task_reads = []
    for task in tasks:
        task_read = TaskRead(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        task_reads.append(task_read)

    return task_reads


@router.post("/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_new_task(
    task: TaskCreate,
    request: Request,
    session: Session = Depends(get_session)
):
    """Create a new task for authenticated user."""
    user_id = get_current_user_id(request)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized - Invalid or missing token"
        )

    try:
        user_uuid = uuid.UUID(user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    try:
        db_task = create_task(session, task, user_uuid)

        # Convert to TaskRead object
        task_read = TaskRead(
            id=db_task.id,
            title=db_task.title,
            description=db_task.description,
            completed=db_task.completed,
            user_id=db_task.user_id,
            created_at=db_task.created_at,
            updated_at=db_task.updated_at
        )

        return task_read
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid input data: {str(e)}"
        )


@router.put("/tasks/{task_id}", response_model=TaskRead)
def update_existing_task(
    task_id: str,
    task_update: TaskUpdate,
    request: Request,
    session: Session = Depends(get_session)
):
    """Update an existing task for authenticated user."""
    user_id = get_current_user_id(request)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized - Invalid or missing token"
        )

    try:
        task_uuid = uuid.UUID(task_id)
        user_uuid = uuid.UUID(user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID or user ID format"
        )

    db_task = update_task(session, task_uuid, task_update, user_uuid)

    if not db_task:
        # Check if task exists but belongs to another user
        task_exists = session.get(Task, task_uuid)
        if task_exists:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Forbidden - Cannot access another user's task"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

    # Convert to TaskRead object
    task_read = TaskRead(
        id=db_task.id,
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        user_id=db_task.user_id,
        created_at=db_task.created_at,
        updated_at=db_task.updated_at
    )

    return task_read


@router.patch("/tasks/{task_id}/toggle", response_model=TaskRead)
def toggle_task_status(
    task_id: str,
    request: Request,
    session: Session = Depends(get_session)
):
    """Toggle completion status of a task for authenticated user."""
    user_id = get_current_user_id(request)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized - Invalid or missing token"
        )

    try:
        task_uuid = uuid.UUID(task_id)
        user_uuid = uuid.UUID(user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID or user ID format"
        )

    db_task = toggle_task_completion(session, task_uuid, user_uuid)

    if not db_task:
        # Check if task exists but belongs to another user
        task_exists = session.get(Task, task_uuid)
        if task_exists:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Forbidden - Cannot access another user's task"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

    # Convert to TaskRead object
    task_read = TaskRead(
        id=db_task.id,
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        user_id=db_task.user_id,
        created_at=db_task.created_at,
        updated_at=db_task.updated_at
    )

    return task_read


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_task(
    task_id: str,
    request: Request,
    session: Session = Depends(get_session)
):
    """Delete a task for authenticated user."""
    user_id = get_current_user_id(request)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized - Invalid or missing token"
        )

    try:
        task_uuid = uuid.UUID(task_id)
        user_uuid = uuid.UUID(user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID or user ID format"
        )

    success = delete_task(session, task_uuid, user_uuid)

    if not success:
        # Check if task exists but belongs to another user
        task_exists = session.get(Task, task_uuid)
        if task_exists:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Forbidden - Cannot access another user's task"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )