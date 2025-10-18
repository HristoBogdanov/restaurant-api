from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from services.user_service import get_current_user
from DTOs.user_dtos import UserCreate, UserOut, Token
import models_declarative, auth
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(
    prefix="",
    tags=["Users"]
)

@router.post("/register", response_model=UserOut)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models_declarative.User).filter(models_declarative.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already taken")
    hashed_password = auth.hash_password(user.password)
    new_user = models_declarative.User(username=user.username, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/admin-only", response_model=UserOut)
def read_admin_data(current_user: models_declarative.User = Depends(get_current_user)):
    if(current_user.role != "admin"):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")
    return current_user

@router.post("/token", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models_declarative.User).filter(models_declarative.User.username == form_data.username).first()
    if not user or not auth.verify_password(form_data.password, user.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorect username or password")
    
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/user/me", response_model=UserOut)
def read_users_me(current_user: models_declarative.User = Depends(get_current_user)):
    if current_user.role not in "user":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not a user")
    else:
        return current_user