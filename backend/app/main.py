"""App entry point: creates the FastAPI app, the database tables, and mounts the routers."""

from fastapi import FastAPI

from . import models  # noqa: F401  (imported so its tables register on Base)
from .database import Base, engine
from .routers import todos

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Todo API")
app.include_router(todos.router)
