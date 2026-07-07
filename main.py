"""
Task Manager API — Project 2: Backend API Development
DecodeLabs Industrial Training Kit

Demonstrates:
- RESTful endpoint naming (resources as nouns, HTTP verbs as actions)
- Request validation via Pydantic (the "Gatekeeper Rule")
- Correct use of HTTP status codes (the "server's tone")
- Basic error handling for missing resources
"""

import os
import logging

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import List

from models import Task, TaskCreate, TaskUpdate
from store import store

logger = logging.getLogger("task_api")

app = FastAPI(
    title="Task Manager API",
    description="A simple backend API for managing tasks — DecodeLabs Project 2",
    version="1.0.0",
)

# CORS: allow the frontend (e.g. a Next.js app on Vercel) to call this API.
# Set ALLOWED_ORIGINS as a comma-separated env var in production; defaults
# to "*" for local development only.
allowed_origins = os.getenv("ALLOWED_ORIGINS", "*").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    """Catch-all handler so unexpected errors never leak stack traces to the
    client (the 'Gatekeeper Rule': never trust the client, and never expose
    internals to it either). Logs the real error server-side, returns a
    clean 500 to the caller."""
    logger.exception("Unhandled error on %s %s", request.method, request.url)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error"},
    )


@app.get("/", tags=["Health"])
def root():
    """Basic health check endpoint."""
    return {"status": "ok", "message": "Task Manager API is running"}


@app.get("/health", tags=["Health"])
def health_check():
    """Dedicated health endpoint for uptime monitors and hosting platforms
    (e.g. Render's health check path)."""
    return {"status": "healthy"}


@app.get("/tasks", response_model=List[Task], tags=["Tasks"])
def list_tasks():
    """Retrieve all tasks."""
    return store.list_tasks()


@app.get("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def get_task(task_id: int):
    """Retrieve a single task by id. Returns 404 if it doesn't exist."""
    task = store.get_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    return task


@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["Tasks"])
def create_task(payload: TaskCreate):
    """Create a new task. Validation happens automatically via TaskCreate."""
    return store.create_task(payload)


@app.put("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def update_task(task_id: int, payload: TaskUpdate):
    """Update an existing task. Returns 404 if the task doesn't exist."""
    updated = store.update_task(task_id, payload)
    if updated is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    return updated


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Tasks"])
def delete_task(task_id: int):
    """Delete a task. Returns 404 if it doesn't exist, 204 on success."""
    deleted = store.delete_task(task_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    return None
