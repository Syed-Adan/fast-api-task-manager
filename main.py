from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel

from database import engine, Base, SessionLocal
import models


app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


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
def get_tasks(db=Depends(get_db)):
    return db.query(models.Task).all()


@app.post("/tasks")
def create_task(task: Task, db=Depends(get_db)):
    new_task = models.Task(
        title=task.title,
        completed=task.completed
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


@app.get("/tasks/{id}")
def get_task(id: int, db=Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == id).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@app.put("/tasks/{id}")
def update_task(id: int, updated_task: Task, db=Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == id).first()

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
def delete_task(id: int, db=Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == id).first()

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