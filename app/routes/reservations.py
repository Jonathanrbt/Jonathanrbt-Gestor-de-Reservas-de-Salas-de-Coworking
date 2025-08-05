from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.utils.deps import get_db
from app.models.reservation import Reservation
from datetime import time, datetime

router = APIRouter()

@router.get("/")
def get_reservations(db: Session = Depends(get_db)):
    return db.query(Reservation).all()

@router.get("/{reservation_id}")
def get_reservation(reservation_id: int, db: Session = Depends(get_db)):
    reservation = db.query(Reservation).filter(Reservation.id == reservation_id).first()
    if not reservation:
        raise HTTPException(status_code=404, detail="Reservation not found")
    return reservation

@router.post("/")
def create_reservation(reservation: dict, db: Session = Depends(get_db)):
    # Parse las horas
    start_time = datetime.strptime(reservation["hora_inicio"], "%H:%M").time()
    end_time = datetime.strptime(reservation["hora_fin"], "%H:%M").time()
    date = datetime.strptime(reservation["fecha"], "%Y-%m-%d").date()

    # Validación de lógica de tiempo
    if start_time >= end_time:
        raise HTTPException(status_code=400, detail="La hora de inicio debe ser antes de la hora final.")

    # Validar solapamientos
    overlapping = db.query(Reservation).filter(
        Reservation.fecha == date,
        Reservation.hora_inicio < end_time,
        Reservation.hora_fin > start_time
    ).first()

    if overlapping:
        raise HTTPException(
            status_code=400,
            detail="Ya existe una reserva en ese horario."
        )

    # Crear reserva
    new_reservation = Reservation(
        usuario_id=reservation["usuario_id"],
        sala_id=reservation["sala_id"],
        fecha=date,
        hora_inicio=start_time,
        hora_fin=end_time
    )
    db.add(new_reservation)
    db.commit()
    db.refresh(new_reservation)
    return new_reservation

@router.delete("/{reservation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reservation(reservation_id: int, db: Session = Depends(get_db)):
    reservation = db.query(Reservation).filter(Reservation.id == reservation_id).first()
    if not reservation:
        raise HTTPException(status_code=404, detail="Reservation not found")
    db.delete(reservation)
    db.commit()
