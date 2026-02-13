from abc import ABC, abstractmethod
from typing import List, Optional
from .models import Task, TaskCreate
from sqlalchemy.orm import Session
from . import models_orm

# 1. เพิ่ม abstractmethod ใน Interface เพื่อให้ Service เรียกใช้งานได้
class ITaskRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[Task]:
        pass

    @abstractmethod
    def create(self, task: TaskCreate) -> Task:
        pass

    @abstractmethod
    def get_by_id(self, task_id: int) -> Optional[Task]:
        pass

    @abstractmethod
    def get_by_title(self, title: str) -> Optional[Task]:
        pass

# 2. InMemory Repository (สำหรับ Test)
class InMemoryTaskRepository(ITaskRepository):
    def __init__(self):
        self.tasks = []
        self.current_id = 1

    def get_all(self) -> List[Task]:
        return self.tasks

    def create(self, task_in: TaskCreate) -> Task:
        task = Task(id=self.current_id, **task_in.model_dump())
        self.tasks.append(task)
        self.current_id += 1
        return task

    def get_by_id(self, task_id: int) -> Optional[Task]:
        return next((t for t in self.tasks if t.id == task_id), None)

    def get_by_title(self, title: str) -> Optional[Task]:
        return next((t for t in self.tasks if t.title == title), None)

# 3. SQL Repository (สำหรับใช้งานจริง)
class SqlTaskRepository(ITaskRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models_orm.TaskORM).all()

    def create(self, task_in: TaskCreate):
        db_task = models_orm.TaskORM(**task_in.model_dump())
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def get_by_id(self, id: int):
        return self.db.query(models_orm.TaskORM).filter(models_orm.TaskORM.id == id).first()

    def get_by_title(self, title: str):
        # ตรวจสอบชื่อ Class ใน models_orm ของคุณ (ตัวอย่างใช้ TaskORM)
        return self.db.query(models_orm.TaskORM).filter(models_orm.TaskORM.title == title).first()
    