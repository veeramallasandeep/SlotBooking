# Slot Booking System 🗓️

A full-stack web application built for seamless time-slot reservations, featuring a React Vite frontend and a stateless Python Flask backend with a MySQL database.

It guarantees atomic transactions, preventing double-booking during high-traffic intervals, and uses Optimistic UI to provide an instant, premium user experience.

---

## 🚀 Quick Start

### 1. Database Setup

Ensure you have MySQL installed and running locally. We have provided an automated SQL initialization script.

1. Open your MySQL client or CLI.
2. Execute `docs/db_setup.sql` (Creates DB and Users).
3. Execute `docs/schema.sql` (Creates Tables and Indexes).

### 2. Backend Setup

The backend runs on **Python 3.x+** and **Flask**.

```bash
cd backend
python -m venv venv

# Windows
.\venv\Scripts\activate
# Mac / Linux
source venv/bin/activate

pip install -r requirements.txt
```

#### Seed Test Data

To populate the database with dummy slots (9 AM - 5 PM) for the next 7 days:

```bash
python seed.py
```

#### Run the Server

```bash
python app.py
```

*API runs on `http://localhost:5000`*

### 3. Frontend Setup

The frontend uses **React**, **Vite**, and modern plain **CSS** (no external UI libraries required).

```bash
cd frontend
npm install
npm run dev
```

*App runs on `http://localhost:5173`*

---

## 🛠️ Environment Variables

The application utilizes two separate `.env` files for security and separation of concerns.

**`backend/.env`**

```env
DB_HOST=localhost
DB_USER=slot_app_user
DB_PASSWORD=secure_password_123
DB_NAME=slot_booking_db
PORT=5000
```

**`frontend/.env`**
*(Note: Create this file manually on your deployment machine if needed)*

```env
VITE_API_URL=http://localhost:5000/api
```

---

## 📦 Production Deployment

To build the frontend for production:

```bash
cd frontend
npm run build
```

This generates an optimized static `/dist` directory that can be served via Nginx, Vercel, or Netlify. The Python backend can be hosted on Render, Railway, or AWS EC2 using Gunicorn.
