# Testing Guide: Slot Booking System

Before running these tests, ensure:

1. Your MySQL server is running.
2. You have executed `docs/db_setup.sql` and `docs/schema.sql`.
3. In `/backend`, run `python seed.py` to generate sample slots for today.

---

## 1. Start the Integration Environment

Open two terminal windows:

**Terminal 1 (Backend)**

```bash
cd backend
# Windows
.\venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
python app.py
```

*(Runs on `http://localhost:5000`)*

**Terminal 2 (Frontend)**

```bash
cd frontend
npm run dev
```

*(Runs on `http://localhost:5173`)*

---

## 2. API Endpoint Testing (cURL / Postman)

### A. Fetch Available Slots (GET)

Replace `YYYY-MM-DD` with today's date.

```bash
curl -X GET "http://localhost:5000/api/slots?date=2023-11-01" -H "Accept: application/json"
```

### B. Book a Slot (POST)

Replace `1` with a valid `slot_id` returned from the GET request.

```bash
curl -X POST "http://localhost:5000/api/bookings" \
     -H "Content-Type: application/json" \
     -d '{
           "slot_id": 1,
           "user_name": "Test User",
           "user_email": "test@example.com"
         }'
```

*Expected Output:* `201 Created` with a success message.

### C. Test Double Booking (Atomic Check)

Run the **exact same POST request** again for `slot_id: 1` immediately.
*Expected Output:* `400 Bad Request` with `{"error": "Slot is already booked"}`.

### D. Verify User Bookings (GET)

```bash
curl -X GET "http://localhost:5000/api/my-bookings?email=test@example.com" -H "Accept: application/json"
```

---

## 3. UI Validation Testing

1. Navigate to `http://localhost:5173`.
2. Ensure the "Previous" and "Next" buttons correctly render different dates.
3. Click an `Available` slot to open the modal.
4. Attempt to submit with an empty form — *HTML5 required attributes should block submission.*
5. Attempt to submit with `invalid-email-format` — *HTML5 type="email" should block submission.*
6. Enter valid details and submit. Observe that the slot immediately turns grey/unavailable (Optimistic UI).
7. Refresh the page to verify the backend persisted the `booked` state.
