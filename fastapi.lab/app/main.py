from fastapi import FastAPI, Depends
from typing import List
from .models import Task, TaskCreate
from .repositories import InMemoryTaskRepository, ITaskRepository, SqlTaskRepository
from .services import TaskService
from .database import SessionLocal
from sqlalchemy.orm import Session
from .database import engine
from . import models_orm

# สร้าง Table ใน Database (ถ้ายังไม่มี)
models_orm.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency สำหรับสร้าง Database Session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Dependency สำหรับสร้าง Service (ฉีด Repository เข้าไป)
def get_task_service(db: Session = Depends(get_db)):
    repo = SqlTaskRepository(db)
    return TaskService(repo)

@app.get("/tasks", response_model=List[Task])
def read_tasks(service: TaskService = Depends(get_task_service)):
    return service.get_tasks()


@app.post("/tasks", response_model=Task)
def create_task(task: TaskCreate, service: TaskService = Depends(get_task_service)):
    # ตรงนี้จะเรียกไปที่ Service ซึ่งมี Validation Logic เช็คชื่อซ้ำอยู่ข้างใน
    return service.create_task(task)

@app.put("/tasks/{task_id}/complete",response_model=Task)
def complete_task(
    task_id: int,service: TaskService = Depends(get_task_service)
):
    return service.mark_task_complete(task_id)