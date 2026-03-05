from sqlalchemy import Column, Integer, String, Text, DateTime, func  # ← Add DateTime here
from sqlalchemy.orm import declarative_base


Base = declarative_base()


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)  # Unique ID with auto-increment  # Unique CNIC (Pakistan National ID)
    name = Column(String(100), nullable=False)       # Name
    email = Column(String(100), unique=True, nullable=False)     # Unique Email                # Password (can be empty initially)
    password = Column(String(100), nullable=True)   
    created_at = Column(DateTime(timezone=True), server_default=func.now())