from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .form_model import Base  # Import Base from form_model.py


class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    subject_name = Column(String(100), nullable=False)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    user = relationship("User", back_populates="subjects")