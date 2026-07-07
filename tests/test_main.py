"""
Automated tests for the Task Manager API.

Run with:  pytest
"""

import pytest
from fastapi.testclient import TestClient

import main
from store import TaskStore


@pytest.fixture(autouse=True)
def reset_store():
    """Give each test a clean, isolated store so tests don't interfere
    with each other (order-independent, repeatable results)."""
    main.store.__dict__.update(TaskStore().__dict__)
    yield


@pytest.fixture
def client():
    return TestClient(main.app)


def test_root(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "healthy"}


def test_list_tasks_empty(client):
    resp = client.get("/tasks")
    assert resp.status_code == 200
    assert resp.json() == []


def test_create_task_success(client):
    resp = client.post("/tasks", json={"title": "Write report", "description": "Q3"})
    assert resp.status_code == 201
    body = resp.json()
    assert body["id"] == 1
    assert body["title"] == "Write report"
    assert body["completed"] is False


def test_create_task_missing_title(client):
    resp = client.post("/tasks", json={"description": "no title"})
    assert resp.status_code == 422


def test_create_task_empty_title(client):
    resp = client.post("/tasks", json={"title": ""})
    assert resp.status_code == 422


def test_get_task_found(client):
    created = client.post("/tasks", json={"title": "Task A"}).json()
    resp = client.get(f"/tasks/{created['id']}")
    assert resp.status_code == 200
    assert resp.json()["title"] == "Task A"


def test_get_task_not_found(client):
    resp = client.get("/tasks/999")
    assert resp.status_code == 404


def test_update_task_success(client):
    created = client.post("/tasks", json={"title": "Task B"}).json()
    resp = client.put(f"/tasks/{created['id']}", json={"completed": True})
    assert resp.status_code == 200
    assert resp.json()["completed"] is True
    assert resp.json()["title"] == "Task B"  # unchanged field preserved


def test_update_task_not_found(client):
    resp = client.put("/tasks/999", json={"completed": True})
    assert resp.status_code == 404


def test_delete_task_success(client):
    created = client.post("/tasks", json={"title": "Task C"}).json()
    resp = client.delete(f"/tasks/{created['id']}")
    assert resp.status_code == 204
    assert client.get(f"/tasks/{created['id']}").status_code == 404


def test_delete_task_not_found(client):
    resp = client.delete("/tasks/999")
    assert resp.status_code == 404


def test_list_tasks_after_create(client):
    client.post("/tasks", json={"title": "Task D"})
    client.post("/tasks", json={"title": "Task E"})
    resp = client.get("/tasks")
    assert resp.status_code == 200
    assert len(resp.json()) == 2
