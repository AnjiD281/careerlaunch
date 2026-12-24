from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.database.dependencies import get_db
from app.models.user import User 
from app.schemas.user import UserCreate, UserResponse, UserLogin, Token_Response
from app.security.password import hash_password, verify_password
from app.security.token import create_access_token
from app.security.dependencies import get_current_user

router = APIRouter(
    prefix="/auth",
    tags= ["Authentication"]
)

@router.post("/register",
             response_model = UserResponse,
             status_code = status.HTTP_201_CREATED)
def register_user(
    user_data : UserCreate,
    db : Session = Depends(get_db)):

    query = select(User).where(User.email == user_data.email)

    existing_user = db.execute(query).scalars().first()

    if existing_user :
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User already Registered"
        )

    new_user = User(
        full_name = user_data.full_name,
        email = user_data.email,
        hashed_password = hash_password(user_data.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post("/login",
             response_model=Token_Response)
def login_user(
    form_data : OAuth2PasswordRequestForm = Depends(),
    db : Session = Depends(get_db)):

    query = select(User).where(User.email == form_data.username)

    user = db.execute(query).scalars().first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    password_is_valid = verify_password(
        form_data.password,
        user.hashed_password)

    if not password_is_valid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid email or password"
        )

    access_token = create_access_token(
        data={"sub" : str(user.id)}
    )
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.get("/me",
            response_model=UserResponse)
def read_current_user(
    current_user : User = Depends(get_current_user)):
    return current_user