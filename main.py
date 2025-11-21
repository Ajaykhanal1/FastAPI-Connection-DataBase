
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from my_app import models, schemas, database

app = FastAPI()

# This creates the database file and tables automatically
models.Base.metadata.create_all(bind=database.engine)

@app.post("/users/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = models.User(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
