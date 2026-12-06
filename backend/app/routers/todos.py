"""/api/todos endpoints."""

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/api/todos", tags=["todos"])


def get_todo_or_404(todo_id: int, db: Session) -> models.Todo:
    todo = db.get(models.Todo, todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@router.get("", response_model=list[schemas.TodoOut])
def list_todos(db: Session = Depends(get_db)):
    return db.scalars(select(models.Todo).order_by(models.Todo.id)).all()


@router.post("", response_model=schemas.TodoOut, status_code=201)
def create_todo(body: schemas.TodoCreate, db: Session = Depends(get_db)):
    todo = models.Todo(text=body.text.strip())
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


@router.get("/{todo_id}", response_model=schemas.TodoOut)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    return get_todo_or_404(todo_id, db)


@router.patch("/{todo_id}", response_model=schemas.TodoOut)
def update_todo(todo_id: int, body: schemas.TodoUpdate, db: Session = Depends(get_db)):
    todo = get_todo_or_404(todo_id, db)
    if body.text is not None:
        todo.text = body.text.strip()
    if body.done is not None:
        todo.done = body.done
    db.commit()
    db.refresh(todo)
    return todo


@router.delete("/{todo_id}", status_code=204)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = get_todo_or_404(todo_id, db)
    db.delete(todo)
    db.commit()
    return Response(status_code=204)
