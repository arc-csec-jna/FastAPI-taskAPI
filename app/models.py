from sqlalchemy import Column,Integer,String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from .db import Base

class User(Base):
    __tablename__ = "users"

    id=Column(Integer, primary_key=True,index=True)
    email = Column(String,unique=True,index=True,nullable=False)

    tasks = relationship("Task",back_populates="owner")


class Task(Base):
    __tablename__ = "tasks"
    id= Column(Integer,primary_key=True,index=True)
    title = Column(String,nullable=False)
    completed = Column(Boolean,default=False)
    priority= Column(Integer,nullable=True)
    user_id = Column(Integer,ForeignKey("users.id"))
    owner = relationship("User",back_populates="tasks")