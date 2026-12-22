from typing import Annotated
import bcrypt
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from starlette import status

from database import SessionLocal
from models import Users  # match your model name in models.py
from .auth import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["users"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]


class PasswordUpdateRequest(BaseModel):
    current_password: str
    new_password: str = Field(min_length=6)


@router.get("/me", status_code=status.HTTP_200_OK)
async def get_user_profile(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication failed",
        )
    db_user = db.query(Users).filter(Users.id == user.get("id")).first()
    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return {
        "id": db_user.id,
        "username": db_user.username,
        "email": db_user.email,
        "role": db_user.role,
    }


@router.put("/password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(
    user: user_dependency,
    db: db_dependency,
    password_request: PasswordUpdateRequest,
):
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication failed",
        )
    db_user = db.query(Users).filter(Users.id == user.get("id")).first()
    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    # Verify the current password against the stored bcrypt hash
    is_valid = bcrypt.checkpw(
        password_request.current_password.encode("utf-8"),
        db_user.hashed_password.encode("utf-8"),
    )
    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Current password is incorrect",
        )

    # Hash and save the new password
    new_hash = bcrypt.hashpw(
        password_request.new_password.encode("utf-8"),
        bcrypt.gensalt(),
    ).decode("utf-8")
    db_user.hashed_password = new_hash
    db.commit()