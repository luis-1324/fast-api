from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta

from ..db.database import get_db
from ..crud import crud
from ..schemas import schemas
from ..security import security

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/register/", response_model=schemas.User)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_email(db, user.email):
        raise HTTPException(400, "El email ya está registrado")
    return crud.create_user(db, user)


@router.post("/token", response_model=schemas.Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, form.username)

    if not user or not security.verify_password(form.password, user.hashed_password):
        raise HTTPException(401, "Credenciales incorrectas")

    token = security.create_access_token(
        {"sub": user.email},
        timedelta(minutes=security.ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    return {"access_token": token, "token_type": "bearer"}


@router.get("/me/", response_model=schemas.User)
def me(current_user: schemas.User = Depends(security.get_current_user)):
    return current_user
