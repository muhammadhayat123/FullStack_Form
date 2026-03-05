from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from config.db import SessionLocal, engine
from models.form_model import Base, User
from fastapi.middleware.cors import CORSMiddleware
# from models.subject_model import Subject
from pydantic import BaseModel
from typing import List


Base.metadata.create_all(bind=engine)
app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


 # Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class userCreate(BaseModel):
    name: str
    email: str
    password: str

class userResponse(userCreate):
    id: int
    class Config:
        orm_mode = True


@app.post("/users/", response_model=userResponse)
def create_user(user: userCreate, db: Session = Depends(get_db)):
    db_user = User(
        name=user.name, 
        email=user.email, 
        password=user.password
        )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
