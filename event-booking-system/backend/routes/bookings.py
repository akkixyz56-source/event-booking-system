from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import get_db
from models.booking import Booking
from models.event import Event

router = APIRouter()


# ✅ Request Schema (IMPORTANT)
class BookingRequest(BaseModel):
    event_id: int
    tickets: int


# =========================
# CREATE BOOKING
# =========================
@router.post("/bookings")
def create_booking(data: BookingRequest, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == data.event_id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    if event.available_seats < data.tickets:
        raise HTTPException(status_code=400, detail="Not enough seats")

    # reduce seats
    event.available_seats -= data.tickets

    booking = Booking(
        user_id=1,  # TEMP
        event_id=data.event_id,
        tickets=data.tickets,
        status="pending"
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {"message": "Booking successful"}


# =========================
# GET ALL BOOKINGS
# =========================
@router.get("/bookings")
def get_bookings(db: Session = Depends(get_db)):
    return db.query(Booking).all()


# =========================
# CANCEL BOOKING
# =========================
@router.post("/bookings/{id}/cancel")
def cancel_booking(id: int, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.id == id).first()

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.status == "cancelled":
        raise HTTPException(status_code=400, detail="Already cancelled")

    event = db.query(Event).filter(Event.id == booking.event_id).first()

    # restore seats
    event.available_seats += booking.tickets

    booking.status = "cancelled"

    db.commit()

    return {"message": "Booking cancelled successfully"}