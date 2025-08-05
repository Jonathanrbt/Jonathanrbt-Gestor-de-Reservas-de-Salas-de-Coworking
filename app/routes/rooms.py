from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from app.models.room import Room as RoomModel
from app.utils.deps import get_db
from app.utils.security import require_admin

router = APIRouter()

class RoomIn(BaseModel):
    nombre: str
    sede: str
    capacidad: int
    recursos: List[str]

class RoomOut(RoomIn):
    id: int
    class Config:
        orm_mode = True

@router.get("/", response_model=List[RoomOut])
def get_rooms(db: Session = Depends(get_db)):
    return db.query(RoomModel).all()

@router.post("/", response_model=RoomOut, dependencies=[Depends(require_admin)])
def create_room(data: RoomIn, db: Session = Depends(get_db)):
    room = RoomModel(**data.dict())
    db.add(room)
    db.commit()
    db.refresh(room)
    return room

@router.put("/{room_id}", response_model=RoomOut, dependencies=[Depends(require_admin)])
def update_room(room_id: int, data: RoomIn, db: Session = Depends(get_db)):
    room = db.query(RoomModel).filter(RoomModel.id == room_id).first()
    if not room:
        raise HTTPException(404, "Sala no encontrada")
    for k, v in data.dict().items(): setattr(room, k, v)
    db.commit(); db.refresh(room)
    return room

@router.delete("/{room_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_admin)])
def delete_room(room_id: int, db: Session = Depends(get_db)):
    db.query(RoomModel).filter(RoomModel.id == room_id).delete()
    db.commit()