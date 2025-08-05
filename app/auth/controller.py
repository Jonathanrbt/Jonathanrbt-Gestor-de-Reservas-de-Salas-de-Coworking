from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
from fastapi_jwt_auth import AuthJWT
from app.auth.model import UserRegister, UserLogin, UserOut
from app.auth.service import create_user, authenticate_user, get_user
from app.utils.deps import get_db

router = APIRouter()

@router.post("/register", response_model=UserOut)
def register(data: UserRegister, db: Session = Depends(get_db)):
    try:
        user = create_user(db, data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return user

@router.post("/login")
def login(data: UserLogin, Authorize: AuthJWT = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, data.email, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    token = Authorize.create_access_token(
        subject=str(user.id),
        user_claims={"role": user.role},
        expires_time=timedelta(hours=1)
    )
    return {"access_token": token}

@router.get("/me", response_model=UserOut)
def me(Authorize: AuthJWT = Depends(), db: Session = Depends(get_db)):
    Authorize.jwt_required()
    uid = int(Authorize.get_jwt_subject())
    user = get_user(db, uid)
    return user