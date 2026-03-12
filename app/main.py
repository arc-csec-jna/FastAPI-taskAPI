from fastapi import FastAPI,Depends
from .db import Base,engine,get_db
from . import models,schemas,crud
from sqlalchemy.orm import Session

app = FastAPI(title="Todo API(Multi user ready)")


Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/create",response_model=schemas.UserOut) #create user endpoint
def create_user(user:schemas.UserCreate,db:Session = Depends(get_db)):
    return crud.create_user(db,user)

@app.post("/tasks",response_model=schemas.TaskOut)
def create_task(task:schemas.TaskCreate,user_id:int,db:Session = Depends(get_db)):
    return crud.create_task(db,task,user_id)

@app.get("/users/{user_id}/tasks",response_model=list[schemas.TaskOut])
def get_user_task(user_id:int,db:Session = Depends(get_db)):
    return crud.get_user_tasks(db,user_id)

@app.get("/tasks",response_model=list[schemas.TaskOut])
def get_tasks(db:Session = Depends(get_db)):
    return crud.get_tasks(db)

@app.get("/tasks/{task_id}",response_model=schemas.TaskOut)
def get_task_id(task_id:int,db:Session = Depends(get_db)):
    return crud.get_tasks_id(db,task_id)

@app.patch("/tasks/{task_id}")
def patch_tasks(task_id:int,task:schemas.TaskPatch,db:Session = Depends(get_db)):
    return crud.patch_tasks_id(db,task_id,task)
@app.delete("tasks/{task_id}")
def delete_tasks(task_id:int,db:Session = Depends(get_db)):
    return crud.delete_task_id(db,task_id)