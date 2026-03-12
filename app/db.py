from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

db_URL = "sqlite:///./todo.db"

engine = create_engine(db_URL, connect_args={"check_same_thread":False}) #connection interface to the database

Session_Local = sessionmaker(autocommit=False,autoflush=False,bind=engine) #this is how I talk to the database

Base = declarative_base() #this is the base class for database models

def get_db(): #dependency injection
    db = Session_Local()
    try:
        yield db
    finally:
        db.close()