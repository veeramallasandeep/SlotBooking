# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import execute_query, book_slot_atomic
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({"message": "Slot Booking API is running"})

@app.route("/api/slots", methods=["GET"])
def get_slots():
    """Returns a list of all slots for a specific date."""
    date_str = request.args.get('date')
    if not date_str:
        return jsonify({"error": "Date parameter is required (YYYY-MM-DD)"}), 400
        
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        
        query = """
            SELECT id, 
                   DATE_FORMAT(start_time, '%Y-%m-%dT%H:%i:%sZ') as start_time, 
                   DATE_FORMAT(end_time, '%Y-%m-%dT%H:%i:%sZ') as end_time, 
                   is_available 
            FROM slots 
            WHERE DATE(start_time) = %(date_str)s
            ORDER BY start_time ASC
        """
        # Ensure we pass a tuple as expected by mysql-connector
        slots = execute_query(query, {'date_str': date_str})
        return jsonify(slots)
    except ValueError:
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD"}), 400
    except Exception as e:
        print(f"Error fetching slots: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route("/api/bookings", methods=["POST"])
def create_booking():
    """
    Accepts `slot_id` and user details. 
    Updates the `slots` table and inserts into `bookings` within a single SQL transaction.
    """
    data = request.get_json()
    
    # Basic validation
    required_fields = ['slot_id', 'user_name', 'user_email']
    if not data or not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400
        
    try:
        # Attempt to book the slot atomically
        success = book_slot_atomic(
            slot_id=data['slot_id'],
            user_name=data['user_name'],
            user_email=data['user_email']
        )
        
        if success:
            return jsonify({
                "message": "Booking successful",
                "booking": {
                    "slot_id": data['slot_id'],
                    "user_name": data['user_name']
                }
            }), 201
            
    except ValueError as e:
        # Expected business logic errors (e.g., already booked)
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        print(f"Error creating booking: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route("/api/my-bookings", methods=["GET"])
def get_my_bookings():
    """Returns bookings filtered by user email."""
    email = request.args.get('email')
    if not email:
        return jsonify({"error": "Email parameter is required"}), 400
        
    try:
        query = """
            SELECT b.id as booking_id, 
                   b.user_name, 
                   DATE_FORMAT(b.booked_at, '%Y-%m-%dT%H:%i:%sZ') as booked_at,
                   s.id as slot_id,
                   DATE_FORMAT(s.start_time, '%Y-%m-%dT%H:%i:%sZ') as start_time,
                   DATE_FORMAT(s.end_time, '%Y-%m-%dT%H:%i:%sZ') as end_time
            FROM bookings b
            JOIN slots s ON b.slot_id = s.id
            WHERE b.user_email = %s
            ORDER BY s.start_time ASC
        """
        bookings = execute_query(query, (email,))
        return jsonify(bookings)
    except Exception as e:
        print(f"Error fetching bookings: {e}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, port=port)
