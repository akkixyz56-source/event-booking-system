from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import SessionLocal
from models.event import Event
from models.booking import Booking
from routes.auth import admin_only

router = APIRouter(prefix="/admin", tags=["Admin"])


# DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# =========================
# TOTAL EVENTS
# =========================
@router.get("/analytics/events")
def total_events(
    db: Session = Depends(get_db),
    user=Depends(admin_only)
):
    return {"total_events": db.query(Event).count()}


# =========================
# TOTAL REVENUE (simple)
# =========================
@router.get("/admin/analytics/revenue")
def get_revenue(db: Session = Depends(get_db)):
    bookings = db.query(Booking).filter(Booking.status == "paid").all()
    
    revenue = sum(b.tickets * 100 for b in bookings)  # 100 = ticket price

    return {
        "total_revenue": revenue,
        "total_bookings": len(bookings)
    }
    
@router.get("/admin/analytics/events")
def get_event_stats(db: Session = Depends(get_db)):
    total_events = db.query(Event).count()

    return {
        "total_events": total_events
    }