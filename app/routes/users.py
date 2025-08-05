from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.auth.model import UserOut
from app.auth.service import list_users, delete_user
from app.utils.deps import get_db
from app.utils.security import require_admin

router = APIRouter()

@router.get("/", response_model=List[UserOut], dependencies=[Depends(require_admin)])
def all_users(db: Session = Depends(get_db)):
    return list_users(db)

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_admin)])
def remove_user(user_id: int, db: Session = Depends(get_db)):
    delete_user(db, user_id)