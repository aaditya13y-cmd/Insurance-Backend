from fastapi import APIRouter , Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserResponse,Userlogin,Token
from app.auth import verify_token
from fastapi.security import OAuth2PasswordRequestForm
from app.auth import(
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    get_current_user
)

router=APIRouter(prefix="/auth",tags=["Authentication"])


@router.post("/register",response_model=UserResponse,status_code=status.HTTP_201_CREATED)
def register(user:UserCreate,db:Session=Depends(get_db)):
    existing_user=db.query(User).filter(User.email==user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    db_user=User(
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@router.post("/login",response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(),  db: Session = Depends(get_db)):
    user=db.query(User).filter(User.email==form_data.username).first()
    if not user or not verify_password(form_data.password,user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-AUTHENTICATE":"Bearer"},
        )
    token_data={"user_id":user.id,"role":user.role}
    access_token=create_access_token(token_data)
    refresh_token=create_refresh_token(token_data)
    return {
         "access_token":access_token,
         "refresh_token":refresh_token,
         "token_type":"bearer"

    }



@router.post("/refresh",response_model=Token)
def refresh_token(refresh_token:str,db:Session=Depends(get_db)):
    try:
        token_data=verify_token(refresh_token)
    except HTTPException:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    
    user=db.query(User).filter(User.id==token_data.user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    new_token_data={"user_id":user.id,"role":user.role}
    new_access_token=create_access_token(new_token_data)
    new_refresh_token=create_refresh_token(new_token_data)

    return{
        "access_token":new_access_token,
        "refresh_token":new_refresh_token,
        "token_type":"bearer"
    }

@router.get("/me",response_model=UserResponse)
def get_me(current_user:User=Depends(get_current_user)):
    return current_user


@router.post("/logout")
def logout(current_user:User=Depends(get_current_user)):
    return {
        "message":"successfully logout",
        "detail":"Please remove the tokensfrom client storage"
    }






