from sqlalchemy import Column, String, Integer, Boolean
from database import Base

class project_notes(Base):

    __tablename__ = "notes_db"

    id = Column(Integer, primary_key=True, nullable=False)
    notes = Column(String(500), nullable=False)
    

