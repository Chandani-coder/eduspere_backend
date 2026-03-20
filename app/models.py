from sqlalchemy import Column,Integer,String
from app.database import Base

class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    email=Column(String,unique=True,index=True)
    password=Column(String)

class Course(Base):
    __tablename__="courses"

    id=Column(Integer,primary_key=True,index=True)
    title=Column(String)
    description=Column(String)
    youtube_link=Column(String)