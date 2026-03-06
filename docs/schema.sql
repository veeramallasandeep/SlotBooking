-- Schema definition for Slot Booking App
USE slot_booking_db;
-- 1. Slots Table
CREATE TABLE IF NOT EXISTS slots (
    id INT AUTO_INCREMENT PRIMARY KEY,
    start_time DATETIME NOT NULL,
    end_time DATETIME NOT NULL,
    is_available BOOLEAN DEFAULT TRUE,
    -- Ensure we don't insert duplicate slots
    UNIQUE INDEX idx_slot_time (start_time, end_time)
);
-- 2. Bookings Table
CREATE TABLE IF NOT EXISTS bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    slot_id INT NOT NULL,
    user_name VARCHAR(255) NOT NULL,
    user_email VARCHAR(255) NOT NULL,
    booked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    -- Ensure 1-to-1 max relationship (a slot can only be booked once)
    UNIQUE INDEX idx_unique_slot_booking (slot_id),
    -- Foreign Key constraint
    CONSTRAINT fk_slot FOREIGN KEY (slot_id) REFERENCES slots(id) ON DELETE CASCADE
);
-- 3. Additional Indexing for Performance
-- Index start_time for quick filtering by date (GET /api/slots)
CREATE INDEX idx_start_time ON slots(start_time);
-- Index is_available to quickly find available slots during peak times
CREATE INDEX idx_is_available ON slots(is_available);