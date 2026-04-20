from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.event import Event
from schemas.event import EventCreate
from routes.auth import admin_only  # 🔥 important

router = APIRouter()

# =========================
# DB Dependency
# =========================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# =========================
# GET ALL EVENTS (PUBLIC)
# =========================
@router.get("/events")
def get_events(db: Session = Depends(get_db)):
    return db.query(Event).all()


# =========================
# GET SINGLE EVENT (PUBLIC)
# =========================
@router.get("/events/{id}")
def get_event(id: int, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    return event


# =========================
# CREATE EVENT (ADMIN ONLY)
# =========================
@router.post("/events")
def create_event(
    event: EventCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_only)  # 🔥 protect route
):
    new_event = Event(
        name=event.name,
        date=event.date,
        available_seats=event.available_seats
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return {"message": "Event created", "event": new_event}


# =========================
# UPDATE EVENT (ADMIN ONLY)
# =========================
@router.put("/events/{id}")
def update_event(
    id: int,
    event: EventCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_only)  # 🔥 protect route
):
    db_event = db.query(Event).filter(Event.id == id).first()

    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")

    db_event.name = event.name
    db_event.date = event.date
    db_event.available_seats = event.available_seats

    db.commit()
    db.refresh(db_event)

    return {"message": "Event updated", "event": db_event}


# =========================
# DELETE EVENT (ADMIN ONLY)
# =========================
@router.delete("/events/{id}")
def delete_event(
    id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_only)  # 🔥 protect route
):
    db_event = db.query(Event).filter(Event.id == id).first()

    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")

    db.delete(db_event)
    db.commit()

    return {"message": "Event deleted"}