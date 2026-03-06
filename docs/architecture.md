# Slot Booking Requirements & Architecture

## 1. Requirements Finalization

- **Slot Intervals**: 30 minutes slots (e.g., 9:00 AM, 9:30 AM).
- **Booking Constraints**:
  - A user can only book one slot at a time.
  - Slots cannot be double-booked.
  - Real-time availability updates are critical.

## 2. Technical Architecture

**Stateless REST API Design**
The backend will expose a stateless REST API communicating via JSON. Authentication and user state will either be handled client-side or minimally required (e.g., email-based) to maintain statelessness.

**Entity Relationships**

- **Slots**: Represent the time intervals available for booking.
- **Bookings**: Represent a user's reservation of a specific slot.

## 3. Tech Stack

- **Frontend**: React (Vite build)
- **Backend**: Python (Flask)
- **Database**: MySQL

## Directory Structure

```text
/root
├── /backend
│   ├── app.py
│   ├── database.py
│   └── requirements.txt
├── /frontend          (React Vite app)
└── /docs
```
