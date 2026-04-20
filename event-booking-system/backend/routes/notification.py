from fastapi import APIRouter

router = APIRouter(tags=["Notifications"])

@router.get("/notifications")
def get_notifications():
    return [
        {"message": "Booking successful 🎉"},
        {"message": "Payment completed 💳"},
        {"message": "Event reminder 🔔"}
    ]