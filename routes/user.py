from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User
from schemas import UserCreate, UserLogin
from auth import create_token
from passlib.context import CryptContext
from database import get_db

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"])



def hash_password(password):
    return pwd_context.hash(password)


def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)


# 📝 Register
@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    try:
        new_user = User(
            email=user.email,
            password=user.password
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return {"msg": "User created"}
    except Exception as e:
        print("ERROR:", e)  
        raise HTTPException(status_code=500, detail=str(e))


#  Login
@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):
    try:
        db_user = db.query(User).filter(User.email == user.email).first()

        if not db_user:
            raise HTTPException(400, "Invalid email")

        
        if db_user.password != user.password:
            raise HTTPException(400, "Invalid password")

        token = create_token({"user_id": db_user.id})
        return {"access_token": token, "token_type": "bearer"}

    except Exception as e:
        print("ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))