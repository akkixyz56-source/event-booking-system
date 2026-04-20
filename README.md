Event Booking & Ticketing System 🎟️

Overview

This is a full-stack event booking platform where users can browse events, book tickets, and manage bookings. Admins can manage events and view analytics.

---

Tech Stack

- Backend: FastAPI
- Database: SQLite
- Frontend: React.js

---

Features

User

- Register & Login (JWT Authentication)
- Browse events
- Book tickets
- Cancel bookings

Admin

- Create, update, delete events
- View analytics (total events, revenue)

System

- Prevent overbooking
- Basic payment simulation
- Notifications

---

API Endpoints

Auth

- POST /auth/register
- POST /auth/login

Events

- GET /events
- POST /events
- PUT /events/{id}
- DELETE /events/{id}

Bookings

- POST /bookings
- GET /bookings

Admin

- GET /admin/analytics/events
- GET /admin/analytics/revenue

---

How to Run

Backend

uvicorn main:app --reload

Frontend

npm start

---

Output

- Swagger UI: http://127.0.0.1:8000/docs
- Frontend UI: React app

---

Submission

This project was completed as part of a full-stack evaluation task.
