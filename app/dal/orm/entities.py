from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.dal.db_context import Base

class TaskEntity(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(Text)
    duration = Column(Integer)
    project = Column(Text)
    user = Column(Text)
    