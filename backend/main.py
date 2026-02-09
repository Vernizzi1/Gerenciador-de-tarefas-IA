from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Banco em memória
tasks = []

class Task(BaseModel):
    title: str
    description: str
    status: str = "todo"
    priority: str = "normal"

@app.get("/")
def read_root():
    return {"message": "AI Task Manager API"}

@app.get("/tasks")
def get_tasks():
    return tasks

@app.post("/tasks")
def create_task(task: Task):

    if "urgente" in task.description.lower():
        task.priority = "alta"
    tasks.append(task)
    return task