# Task Manager API — Project 2

DecodeLabs Industrial Training Kit — Backend API Development

A simple, well-structured backend API built with FastAPI. Demonstrates REST endpoint design, input validation, and correct HTTP status code usage — the core skills targeted by Project 2.

## Setup

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.
Interactive docs (auto-generated): `http://127.0.0.1:8000/docs`

## Endpoints

| Method | Path           | Description         | Success | Error         |
|--------|----------------|----------------------|---------|---------------|
| GET    | `/tasks`       | List all tasks       | 200     | —             |
| GET    | `/tasks/{id}`  | Get one task         | 200     | 404 if missing|
| POST   | `/tasks`       | Create a task        | 201     | 422 if invalid|
| PUT    | `/tasks/{id}`  | Update a task         | 200     | 404 if missing|
| DELETE | `/tasks/{id}`  | Delete a task         | 204     | 404 if missing|

## Example requests

Create a task:
```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Write report", "description": "Q3 summary"}'
```

List tasks:
```bash
curl http://127.0.0.1:8000/tasks
```

## Project structure

```
task-api/
├── main.py          # FastAPI app + route handlers
├── models.py         # Pydantic schemas (validation)
├── store.py          # In-memory data layer (swap for a real DB in Project 3)
└── requirements.txt
```

## Design notes

- **Validation ("the Gatekeeper Rule")**: all incoming data is checked against Pydantic schemas before touching business logic. Invalid payloads return `422` automatically.
- **RESTful naming**: resources are nouns (`/tasks`), HTTP verbs carry the action (GET/POST/PUT/DELETE) — no `/getTasks` or `/createTask` paths.
- **Status codes**: `201` on create, `200` on read/update, `204` on delete, `404` when a resource doesn't exist.
- **Separation of concerns**: the storage layer (`store.py`) is isolated so it can be swapped for a real database (e.g. PostgreSQL via SQLAlchemy) in a later project without touching the route logic in `main.py`.

## Next steps (Project 3+)

- Replace in-memory `TaskStore` with a real database.
- Add authentication (AuthN) and authorization (AuthZ).
- Add pagination and filtering to `GET /tasks`.
