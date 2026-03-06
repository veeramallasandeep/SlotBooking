-- Database Initialization for Slot Booking Project
-- Execute this script as a root user in MySQL to set up the environment.
-- 1. Create the database
CREATE DATABASE IF NOT EXISTS slot_booking_db;
-- 2. Create a dedicated user with restricted privileges
CREATE USER IF NOT EXISTS 'slot_app_user' @'localhost' IDENTIFIED BY 'secure_password_123';
-- 3. Grant privileges only for the application database
GRANT SELECT,
    INSERT,
    UPDATE,
    DELETE ON slot_booking_db.* TO 'slot_app_user' @'localhost';
-- Apply changes
FLUSH PRIVILEGES;
-- Switch to the new database (Table creation happens in Phase 3, this is just DB init)
USE slot_booking_db;