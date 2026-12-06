"""Pydantic schemas: the shape of API request and response bodies."""

from pydantic import BaseModel, ConfigDict, Field


class TodoCreate(BaseModel):
    text: str = Field(min_length=1)


class TodoUpdate(BaseModel):
    text: str | None = Field(default=None, min_length=1)
    done: bool | None = None


class TodoOut(BaseModel):
    # from_attributes lets FastAPI build this directly from a SQLAlchemy Todo object.
    model_config = ConfigDict(from_attributes=True)

    id: int
    text: str
    done: bool
