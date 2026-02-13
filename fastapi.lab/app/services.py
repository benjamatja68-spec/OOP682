from fastapi import HTTPException, status
from .repositories import ITaskRepository
from .models import TaskCreate

class TaskService:
    def __init__(self, repo: ITaskRepository):
        self.repo = repo

    def get_tasks(self):
        """ดึงรายการ Task ทั้งหมด"""
        return self.repo.get_all()

    def create_task(self, task_data: TaskCreate):
        """สร้าง Task ใหม่ พร้อมตรวจสอบ Validation Logic (ห้ามชื่อซ้ำ)"""
        
        # 1. เช็คว่าชื่อซ้ำหรือไม่ โดยเรียกใช้ get_by_title จาก Repository
        existing_task = self.repo.get_by_title(task_data.title)
        
        if existing_task:
            # 2. ถ้าชื่อซ้ำ ให้ Raise HTTPException ตามโจทย์สั่ง
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Task title already exists"
            )
        
        return self.repo.create(task_data)
    