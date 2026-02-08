from sqlmodel import Session, select
from typing import List, Optional
import uuid
from datetime import datetime

from ..models.task import Task, TaskCreate, TaskUpdate
from ..models.user import User


def create_task(session: Session, task: TaskCreate, user_id: uuid.UUID) -> Task:
    """Create a new task for a specific user."""
    task_data = task.model_dump() if hasattr(task, 'model_dump') else task.dict()
    db_task = Task(**task_data, user_id=user_id)

    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return db_task


def get_tasks_by_user(session: Session, user_id: uuid.UUID) -> List[Task]:
    """Get all tasks for a specific user."""
    statement = select(Task).where(Task.user_id == user_id)
    tasks = session.exec(statement).all()
    return tasks


def get_task_by_id_and_user(session: Session, task_id: uuid.UUID, user_id: uuid.UUID) -> Optional[Task]:
    """Get a specific task by ID and user ID to ensure user ownership."""
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()
    return task


def update_task(session: Session, task_id: uuid.UUID, task_update: TaskUpdate, user_id: uuid.UUID) -> Optional[Task]:
    """Update a task if it belongs to the user."""
    db_task = get_task_by_id_and_user(session, task_id, user_id)

    if not db_task:
        return None

    # Update the task with provided values
    update_data = task_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)

    db_task.updated_at = datetime.utcnow()

    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return db_task


def toggle_task_completion(session: Session, task_id: uuid.UUID, user_id: uuid.UUID) -> Optional[Task]:
    """Toggle the completion status of a task."""
    db_task = get_task_by_id_and_user(session, task_id, user_id)

    if not db_task:
        return None

    db_task.completed = not db_task.completed
    db_task.updated_at = datetime.utcnow()

    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return db_task


def delete_task(session: Session, task_id: uuid.UUID, user_id: uuid.UUID) -> bool:
    """Delete a task if it belongs to the user."""
    db_task = get_task_by_id_and_user(session, task_id, user_id)

    if not db_task:
        return False

    session.delete(db_task)
    session.commit()

    return True