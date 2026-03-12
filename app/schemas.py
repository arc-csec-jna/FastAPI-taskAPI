from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    email: str

class UserOut(BaseModel):
    id:int
    email:str

    class Config:
        from_attributes:True

class TaskCreate(BaseModel):
    title:str
    priority: Optional[int] = None

class TaskPatch(BaseModel):
    title:Optional[str] = None
    completed:Optional[bool] = None
    priority: Optional[int] = None

class TaskOut(BaseModel):
    id:int
    title:str
    completed:bool
    priority:Optional[int]
    user_id:int

    class config:
        from_attributes:True