# Todo App

A minimal to-do app: **React** frontend, **FastAPI** backend, **SQLite** database through **SQLAlchemy**.

Created by Deepanshu B.

> **About this project:** This is a test of using [Claude Code](https://claude.com/claude-code) to build a project. All the code and docs were written by Claude Code from prompts alone, with no code written by hand.

## Project layout

```
backend/
  app/
    main.py          Creates the FastAPI app and tables, mounts routers
    database.py      SQLAlchemy engine, session, Base, get_db dependency
    models.py        ORM models (database tables)
    schemas.py       Pydantic request/response shapes
    routers/
      todos.py       /api/todos endpoints
  requirements.txt   Python dependencies
  todos.db           SQLite database (created automatically on first run)
frontend/
  src/api.js         Every call to the backend lives here
  src/App.jsx        The UI
  vite.config.js     Dev server; proxies /api to the backend
```

## Run it

You need Python 3.10+ and Node.js. Use two terminals.

**1. Backend** (http://localhost:8000)

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn app.main:app --reload
```

**2. Frontend** (http://localhost:5173)

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. The Vite dev server forwards any `/api/...` request to the backend on port 8000, so the frontend calls relative URLs like `/api/todos` and needs no CORS setup.

To start fresh, stop the backend and delete `backend/todos.db`.

## Adding a new resource

Each resource uses the same four pieces. For example, to add `notes`:

1. **Model**: add a `Note` class in `app/models.py`. Its table is created on the next startup.
2. **Schemas**: add `NoteCreate`, `NoteUpdate` and `NoteOut` in `app/schemas.py`.
3. **Router**: create `app/routers/notes.py` with `router = APIRouter(prefix="/api/notes", tags=["notes"])`.
4. **Mount it**: in `app/main.py`, `from .routers import notes` and add `app.include_router(notes.router)`.

`create_all` only creates tables that don't exist yet. It won't add new columns to an existing table. During development, delete `todos.db` after changing a model. For real schema migrations, add Alembic.

---

# API reference

Base URL: `http://localhost:8000/api`. From the frontend, use the relative path `/api`.

All request and response bodies are JSON. Send `Content-Type: application/json` with any request that has a body.

> **Interactive docs:** FastAPI generates live docs while the backend is running. Open http://localhost:8000/docs to try every endpoint in the browser.

## The Todo object

```json
{ "id": 1, "text": "Buy milk", "done": false }
```

| Field  | Type    | Description                       |
|--------|---------|-----------------------------------|
| `id`   | integer | Unique ID, assigned by the server |
| `text` | string  | What needs doing                  |
| `done` | boolean | Whether it's completed            |

## Endpoints

| Method | Path             | Description    | Success |
|--------|------------------|----------------|---------|
| GET    | `/api/todos`     | List all todos | 200     |
| POST   | `/api/todos`     | Create a todo  | 201     |
| GET    | `/api/todos/:id` | Get one todo   | 200     |
| PATCH  | `/api/todos/:id` | Update a todo  | 200     |
| DELETE | `/api/todos/:id` | Delete a todo  | 204     |

### List todos

`GET /api/todos`

```bash
curl http://localhost:8000/api/todos
```

```js
const todos = await fetch("/api/todos").then((r) => r.json());
```

Response `200`:

```json
[{ "id": 1, "text": "Buy milk", "done": false }]
```

### Create a todo

`POST /api/todos`

| Body field | Type   | Required | Rules        |
|------------|--------|----------|--------------|
| `text`     | string | yes      | not empty    |

```bash
curl -X POST http://localhost:8000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"text": "Buy milk"}'
```

```js
const todo = await fetch("/api/todos", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ text: "Buy milk" }),
}).then((r) => r.json());
```

Response `201`:

```json
{ "id": 1, "text": "Buy milk", "done": false }
```

### Get one todo

`GET /api/todos/:id`

```bash
curl http://localhost:8000/api/todos/1
```

```js
const todo = await fetch("/api/todos/1").then((r) => r.json());
```

Response `200`: the Todo object.

### Update a todo

`PATCH /api/todos/:id`

Send only the fields you want to change.

| Body field | Type    | Required | Rules     |
|------------|---------|----------|-----------|
| `text`     | string  | no       | not empty |
| `done`     | boolean | no       |           |

```bash
curl -X PATCH http://localhost:8000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"done": true}'
```

```js
const updated = await fetch("/api/todos/1", {
  method: "PATCH",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ done: true }),
}).then((r) => r.json());
```

Response `200`:

```json
{ "id": 1, "text": "Buy milk", "done": true }
```

### Delete a todo

`DELETE /api/todos/:id`

```bash
curl -X DELETE http://localhost:8000/api/todos/1
```

```js
await fetch("/api/todos/1", { method: "DELETE" });
```

Response `204`: no body.

## Errors

Errors use FastAPI's standard format, with the reason in `detail`.

**404 Not Found**: no todo has that `id`.

```json
{ "detail": "Todo not found" }
```

**422 Unprocessable Entity**: the body failed validation (missing or empty `text`, wrong type, invalid JSON). `detail` lists each problem:

```json
{
  "detail": [
    {
      "type": "string_too_short",
      "loc": ["body", "text"],
      "msg": "String should have at least 1 character"
    }
  ]
}
```

**405 Method Not Allowed**: the method isn't supported on that path.

## Calling the API from React

`frontend/src/api.js` wraps every endpoint in a function and throws an `Error` when a request fails:

```js
import { listTodos, createTodo, updateTodo, deleteTodo } from "./api.js";

const todos = await listTodos();
const todo  = await createTodo("Buy milk");
await updateTodo(todo.id, { done: true });
await deleteTodo(todo.id);
```
