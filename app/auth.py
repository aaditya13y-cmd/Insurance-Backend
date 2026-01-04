from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.schemas import TokenData
from fastapi import HTTPException, status,Depends
from fastapi.security import OAuth2PasswordBearer
from app.database import get_db
from sqlalchemy.orm import Session
from app.models import User
from typing import Optional
from app.config import settings



pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password:str):
    return pwd_context.hash(password)



def verify_password(plain_password:str,hashed_password:str):
    return pwd_context.verify(plain_password,hashed_password)

OAuth2_Scheme=OAuth2PasswordBearer(tokenUrl="auth/login")

def create_access_token(data:dict,expires_delta:Optional[timedelta]=None)->str:
    to_encode=data.copy()
    if expires_delta:
        expire=datetime.utcnow()+expires_delta
    
    else:
         expire=datetime.utcnow()+timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp":expire}) 

    encoded_jwt=jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )    
    return encoded_jwt


def create_refresh_token(data:dict)->str:
    expires_delta=timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    return create_access_token(data,expires_delta)


def verify_token(token:str)->TokenData:
    credentials_exception=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="could not validate credentials",
        headers={"WWW-Authenticate":"Bearer"}
    )

    try:
        payload=jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        user_id:int=payload.get("user_id")
        role:str=payload.get("role")

        if user_id is None or role is None:
            raise credentials_exception
        
        return TokenData(user_id=user_id,role=role)
    except JWTError:
        raise credentials_exception


def get_current_user(
        token:str=Depends(OAuth2_Scheme),
        db:Session=Depends(get_db)

)->User:
    token_data=verify_token(token)
    user=db.query(User).filter(User.id==token_data.user_id).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="user not found"
        )
    return user

def require_role(allowed_roles:list):

    def role_checker(current_user:User=Depends(get_current_user))->User:
        if current_user.role not in allowed_roles:
              raise HTTPException(
                  status_code=status.HTTP_403_FORBIDDEN,
                  detail= f"Acccess denied. Required roles:{','.join(allowed_roles)}"

              )
        return current_user
    return role_checker
    
    





