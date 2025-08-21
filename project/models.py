from sqlalchemy import Column, String, Integer, Boolean
from .database import Base

class URL(Base):
    __tablename__='urls'
    id = Column(Integer, primary_key= True, index=True)
    target_url = Column(String,index=True)
    short_key= Column(String, unique=True, index=True)
    is_active= Column(Boolean, default=True)
    clicks=Column(Integer, default=0)
