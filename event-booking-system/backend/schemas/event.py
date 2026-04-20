from pydantic import BaseModel

class EventCreate(BaseModel):
    title: str
    description: str
    date: str
    total_seats: int
    available_seats: int
    price: int