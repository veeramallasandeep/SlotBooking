import os
from datetime import datetime, timedelta
from database import get_connection

def seed_slots(days=7):
    """
    Populates the slots table with 30-minute intervals from 9:00 AM to 5:00 PM
    for the next `days` days.
    """
    print(f"Seeding slots for the next {days} days...")
    conn = get_connection()
    if not conn:
        print("Could not connect to database. Make sure db_setup.sql was executed and .env is correct.")
        return
        
    cursor = conn.cursor()
    
    try:
        # Generate dates starting from today
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        
        slots_added = 0
        
        for day in range(days):
            current_date = today + timedelta(days=day)
            
            # Start at 9:00 AM
            start_time = current_date.replace(hour=9, minute=0)
            # End at 5:00 PM (last slot starts at 4:30 PM)
            end_time = current_date.replace(hour=17, minute=0)
            
            current_slot_start = start_time
            while current_slot_start < end_time:
                current_slot_end = current_slot_start + timedelta(minutes=30)
                
                # Use INSERT IGNORE to avoid duplicate key errors if run multiple times
                query = """
                INSERT IGNORE INTO slots (start_time, end_time, is_available)
                VALUES (%s, %s, TRUE)
                """
                cursor.execute(query, (current_slot_start, current_slot_end))
                slots_added += cursor.rowcount
                
                current_slot_start = current_slot_end
                
        conn.commit()
        print(f"Successfully seeded {slots_added} new slots.")
        
    except Exception as e:
        conn.rollback()
        print(f"Error seeding slots: {e}")
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    seed_slots()
