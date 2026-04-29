from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Task
from schemas import TaskCreate
from auth import get_current_user
from database import get_db

router = APIRouter()



#  Create task
@router.post("/task")
def create_task(task: TaskCreate,
                db: Session = Depends(get_db),
                user = Depends(get_current_user)):

    new_task = Task(title=task.title, user_id=user.id)
    db.add(new_task)
    db.commit()
    return {"msg": "Task created"}


# Get user all tasks
@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db),
              user = Depends(get_current_user)):

    tasks = db.query(Task).filter(Task.user_id == user.id).all()
    return tasks

# get one task
@router.get("/task/{task_id}")
def get_task(task_id: int,
             db: Session = Depends(get_db),
             user = Depends(get_current_user)):

    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user.id   
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found or not authorized")

    return task


@router.put("/task/{task_id}")
def update_task(task_id: int,
                task: TaskCreate,
                db: Session = Depends(get_db),
                user = Depends(get_current_user)):

    db_task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user.id 
    ).first()

    if not db_task:
        return {"error": "Task not found or not authorized"}

    db_task.title = task.title
    db.commit()
    return {"msg": "Task updated"}


@router.delete("/task/{task_id}")
def delete_task(task_id: int,
                db: Session = Depends(get_db),
                user = Depends(get_current_user)):

    db_task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user.id   
    ).first()

    if not db_task:
        return {"error": "Task not found or not authorized"}

    db.delete(db_task)
    db.commit()
    return {"msg": "Task deleted"}