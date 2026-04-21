from sqlalchemy.orm import Session
from sqlalchemy import select
from . import models, schemas
from typing import Optional, List

def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()

def get_tasks(
    db: Session, 
    skip: int = 0, 
    limit: int = 100, 
    status: Optional[models.TaskStatus] = None,
    priority: Optional[models.Priority] = None
):
    query = db.query(models.Task)
    if status is not None:
        query = query.filter(models.Task.status == status)
    if priority is not None:
        query = query.filter(models.Task.priority == priority)
    
    return query.order_by(models.Task.created_at.desc()).offset(skip).limit(limit).all()

def create_task(db: Session, task: schemas.TaskCreate):
    db_task = models.Task(**task.model_dump())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def update_task(db: Session, task_id: int, task: schemas.TaskUpdate):
    db_task = get_task(db, task_id)
    if not db_task:
        return None
    
    update_data = task.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_task, key, value)
    
    db.commit()
    db.refresh(db_task)
    return db_task

def delete_task(db: Session, task_id: int) -> bool:
    db_task = get_task(db, task_id)
    if not db_task:
        return False
    
    db.delete(db_task)
    db.commit()
    return True

def toggle_task_status(db: Session, task_id: int):
    db_task = get_task(db, task_id)
    if not db_task:
        return None
    
    if db_task.status == models.TaskStatus.COMPLETED:
        db_task.status = models.TaskStatus.PENDING
    else:
        db_task.status = models.TaskStatus.COMPLETED
        
    db.commit()
    db.refresh(db_task)
    return db_task
