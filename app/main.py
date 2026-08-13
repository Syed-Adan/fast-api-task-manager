from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models.task import Task as TaskModel


app = FastAPI()

Base.metadata.create_all(bind=engine)


class Task(BaseModel):
    title: str
    completed: bool


@app.get("/")
def home():
    return {
        "message": "Hello AI Engineer!"
    }


@app.get("/about")
def about():
    return {
        "name": "Adan Tabish Azeem",
        "role": "AI & ML Student",
        "goal": "AI Agent Engineer"
    }


@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    return db.query(TaskModel).all()


@app.post("/tasks")
def create_task(task: Task, db: Session = Depends(get_db)):
    new_task = TaskModel(
        title=task.title,
        completed=task.completed
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


@app.get("/tasks/{id}")
def get_task(id: int, db: Session = Depends(get_db)):
    task = db.query(TaskModel).filter(TaskModel.id == id).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@app.put("/tasks/{id}")
def update_task(id: int, updated_task: Task, db: Session = Depends(get_db)):
    task = db.query(TaskModel).filter(TaskModel.id == id).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.title = updated_task.title
    task.completed = updated_task.completed

    db.commit()
    db.refresh(task)

    return task


@app.delete("/tasks/{id}")
def delete_task(id: int, db: Session = Depends(get_db)):
    task = db.query(TaskModel).filter(TaskModel.id == id).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return {
        "message": "Task deleted successfully"
    }
