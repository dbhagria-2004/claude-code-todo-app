# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Author

This project was created by Deepanshu B.

## Overview

A minimal to-do app: React (Vite) frontend, FastAPI backend, SQLite database through SQLAlchemy 2.x. Keep it minimal. Don't add a state library, router, UI framework or extra backend layers (services, repositories) unless asked.

## Commands

```bash
# Backend (port 8000); venv lives in backend/.venv. Run from backend/.
cd backend && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cd backend && .venv/bin/uvicorn app.main:app --reload

# Frontend (port 5173)
cd frontend && npm install
cd frontend && npm run dev
cd frontend && npm run build
```

`.claude/launch.json` defines `backend` and `frontend` configs for running both from the desktop app.

There are no tests or linters. Verify API changes with curl or at http://localhost:8000/docs, and UI changes in the browser with both servers running.

## Architecture

**Backend (`backend/app/`)** is split by layer, and each resource follows the same pattern:
- `database.py` holds the engine, `SessionLocal`, the declarative `Base`, and `get_db()`, a FastAPI dependency that yields one session per request.
- `models.py` holds the SQLAlchemy ORM tables, written in 2.x `Mapped[...]` / `mapped_column` style.
- `schemas.py` holds the Pydantic models. `*Create` and `*Update` validate input, so bad bodies get FastAPI's default 422. `*Out` has `from_attributes=True`, so routes can return ORM objects directly.
- `routers/<resource>.py` defines an `APIRouter` with `prefix="/api/<resource>"`. Each route takes `db: Session = Depends(get_db)` and commits explicitly.
- `main.py` imports `models` (so tables register on `Base`), runs `Base.metadata.create_all()` at startup, and includes each router. A new router must be included here.
- There's no Alembic. `create_all` won't alter existing tables, so delete `backend/todos.db` after changing a model during development.

**Frontend → backend:** `vite.config.js` proxies `/api` to `localhost:8000`, so the frontend uses relative URLs and the backend has no CORS middleware. If the frontend is ever served from a different origin, CORS must be added.

**Frontend (`frontend/src/`):** `api.js` is the only file that calls `fetch`. `App.jsx` routes every mutation through `run()`, which performs the call and then reloads the full list from `GET /api/todos`.

## Working style

When building anything new here, use the `build-together` skill (`.claude/skills/build-together/SKILL.md`): agree on a structure first, build one step at a time, and have the user explain each step back before moving on.

To review what was last pushed, use the `code-reviewer` subagent (`.claude/agents/code-reviewer.md`). It runs on Sonnet 5 at low effort and only reads and reports.

README.md is the API reference. When you add or change an endpoint, update its table and its curl/fetch examples there.
