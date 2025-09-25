from sqlalchemy import Column, Integer, String, Text
from .database import Base

class Report(Base):
    __tablename__ = 'reports'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    category = Column(String, index=True)
    ai_analysis = Column(Text)
