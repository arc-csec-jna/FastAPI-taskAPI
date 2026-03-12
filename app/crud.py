from sqlalchemy.orm import Session
from . import models,schemas
from fastapi import HTTPException

def create_user(db: Session, user:schemas.UserCreate):
    db_user= models.User(email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def create_task(db:Session, task:schemas.TaskCreate,user_id:int):
    db_task = models.Task(title=task.title,priority=task.priority,completed=False,user_id=user_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_tasks(db:Session):
    return db.query(models.Task).all()
    
def get_user_tasks(db:Session,user_id:int):
    return db.query(models.Task).filter(models.Task.user_id == user_id).all()

def get_tasks_id(db:Session,task_id:int):
    db_get_taskid = db.query(models.Task).filter(models.Task.id == task_id).first()

    if not db_get_taskid:
        raise HTTPException(status_code=404,detail="task not found")
    
    return db_get_taskid

def patch_tasks_id(db:Session,task_id:int,task_patch:schemas.TaskPatch):
    db_patch_task = db.query(models.Task).filter(models.Task.id == task_id).first()

    if not db_patch_task:
        raise HTTPException(status_code=404,detail="task not found")
    
    update_data = task_patch.model_dump(exclude_unset=True)

    for field,value in update_data.items():
        setattr(db_patch_task,field,value)
    db.commit()
    db.refresh(db_patch_task)

    return db_patch_task

def delete_task_id(db:Session,task_id:int):
    db_delete_task = db.query(models.Task).filter(models.Task.id == task_id).first()

    if not db_delete_task:
        return None

    db.delete(db_delete_task)
    db.commit()

    return {"message": "Task Deleted Successfully"}