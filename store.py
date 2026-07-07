"""
In-memory storage layer.

This stands in for a real database for Project 2. It's isolated into its
own module so that swapping in Postgres/SQLAlchemy later (Project 3) only
requires changing this file, not the route handlers in main.py.
"""

from typing import Dict, List, Optional
from models import Task, TaskCreate, TaskUpdate


class TaskStore:
    def __init__(self) -> None:
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def list_tasks(self) -> List[Task]:
        return list(self._tasks.values())

    def get_task(self, task_id: int) -> Optional[Task]:
        return self._tasks.get(task_id)

    def create_task(self, payload: TaskCreate) -> Task:
        task = Task(id=self._next_id, **payload.model_dump())
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def update_task(self, task_id: int, payload: TaskUpdate) -> Optional[Task]:
        existing = self._tasks.get(task_id)
        if existing is None:
            return None
        updated_fields = payload.model_dump(exclude_unset=True)
        updated_task = existing.model_copy(update=updated_fields)
        self._tasks[task_id] = updated_task
        return updated_task

    def delete_task(self, task_id: int) -> bool:
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False


# Single shared instance imported by main.py
store = TaskStore()
