import os
import mysql.connector
from mysql.connector import pooling
from mysql.connector.errors import Error
from dotenv import load_dotenv

# Load environment variables from the current directory (backend/.env)
load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

# Create connection pool
db_config = {
    "host": os.getenv('DB_HOST', 'localhost'),
    "user": os.getenv('DB_USER', 'slot_app_user'),
    "password": os.getenv('DB_PASSWORD', 'secure_password_123'),
    "database": os.getenv('DB_NAME', 'slot_booking_db'),
    "autocommit": False
}

try:
    connection_pool = mysql.connector.pooling.MySQLConnectionPool(
        pool_name="booking_pool",
        pool_size=5,
        pool_reset_session=True,
        **db_config
    )
except Error as e:
    print(f"Error creating connection pool: {e}")
    connection_pool = None

def get_connection():
    """Retrieve a connection from the pool."""
    if connection_pool is None:
        raise Exception("Connection pool is not initialized")
    return connection_pool.get_connection()

def cursor_to_dict(cursor):
    """
    Data Serialization Helper.
    Converts MySQL row tuples into JSON-friendly Python dictionaries.
    """
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]

def execute_query(query, params=None, fetch=True):
    """Helper for executing a query and managing the cursor and connection."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        if params is not None:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
            
        if fetch:
            return cursor_to_dict(cursor)
        conn.commit()
    except Error as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()

def book_slot_atomic(slot_id, user_name, user_email):
    """
    Business Logic.
    Implements a transaction to ensure a slot cannot be booked 
    if `is_available` is False (Atomic updates).
    """
    conn = get_connection()
    cursor = conn.cursor()
    try:
        # Start transaction automatically because autocommit=False
        
        # 1. Check if the slot is available and lock the row for update
        cursor.execute(
            "SELECT is_available FROM slots WHERE id = %s FOR UPDATE", 
            (slot_id,)
        )
        row = cursor.fetchone()
        
        if not row:
            raise ValueError("Slot not found")
        
        if not row[0]: # is_available is False
            raise ValueError("Slot is already booked")
            
        # 2. Update slot availability
        cursor.execute(
            "UPDATE slots SET is_available = FALSE WHERE id = %s",
            (slot_id,)
        )
        
        # 3. Create booking record
        cursor.execute(
            "INSERT INTO bookings (slot_id, user_name, user_email) VALUES (%s, %s, %s)",
            (slot_id, user_name, user_email)
        )
        
        # Commit transaction
        conn.commit()
        return True
        
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()
