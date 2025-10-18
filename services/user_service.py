from sqlalchemy.orm import Session
from fastapi import HTTPException, Depends
from fastapi import status
from fastapi.security import OAuth2PasswordBearer
import models_declarative, auth
from database import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials",
        headers={"WWW-Authenticate" : "Bearer"}
    )

    try:
        payload = auth.decode_token(token)
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except:
        raise credentials_exception
    
    user = db.query(models_declarative.User).filter(models_declarative.User.username == username).first()
    if user is None:
        raise credentials_exception
    return user