from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


# Temporary in-memory database
tasks = [
    {
        "id": 1,
        "title": "Study FastAPI",
        "completed": False
    },
    {
        "id": 2,
        "title": "Solve 2 LeetCode Problems",
        "completed": True
    }
]

# Pydantic model for incoming request data
class Task(BaseModel):
    title: str
    completed: bool

app = FastAPI()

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

# Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks

# Create a new task
@app.post("/tasks")
def create_task(task: Task):

    new_id = len(tasks) + 1

    new_task = {
        "id": new_id,
        "title": task.title,
        "completed": task.completed
    }

    tasks.append(new_task)

    return new_task

@app.get("/tasks/{id}")
def get_task(id: int):
    for task in tasks:
        if task["id"] == id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.put("/tasks/{id}")
def update_task(id: int, updated_task: Task):
    for task in tasks:
        if task["id"]==id:
            task["title"] = updated_task.title
            task["completed"]=updated_task.completed
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{id}")
def delete_task(id:int):
    for task in tasks:
        if task["id"]==id:
            tasks.remove(task)
            return{"message": "Task deleted"}
    raise HTTPException(status_code=404, detail="Task not found")
