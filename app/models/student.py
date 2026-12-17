from sqlalchemy import Column, Integer, String
from app.database.connection import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    marks = Column(Integer, nullable=False)