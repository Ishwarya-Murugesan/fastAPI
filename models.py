from database import Base 
from sqlalchemy import Column,Integer,String,Boolean
class Todo(Base):
    __tablename__=""