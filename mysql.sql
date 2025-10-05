-- init_db.sql
CREATE DATABASE IF NOT EXISTS hotel5;
USE hotel5;

CREATE TABLE IF NOT EXISTS room5 (
  id INT AUTO_INCREMENT PRIMARY KEY,
  room_number VARCHAR(10) NOT NULL,
  floor INT NOT NULL,
  price DECIMAL(10,2) NOT NULL,
  star INT NOT NULL
);

CREATE TABLE IF NOT EXISTS bookings5 (
  id INT AUTO_INCREMENT PRIMARY KEY,
  room_id INT NOT NULL,
  customer_name VARCHAR(100) NOT NULL,
  phone VARCHAR(20) NOT NULL,
  checkin DATE NOT NULL,
  checkout DATE NOT NULL,
  total_price DECIMAL(10,2) NOT NULL,
  booking_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (room_id) REFERENCES room5(id) ON DELETE CASCADE
);

USE hotel5;

-- Remove all rows first to start fresh
DELETE FROM room5;

-- Insert 10 unique 4-star rooms
INSERT INTO room5 (room_number, floor, price, star) VALUES
('401', 4, 3000.00, 4),
('402', 4, 3200.00, 4),
('403', 4, 3500.00, 4),
('404', 4, 3100.00, 4),
('405', 4, 3300.00, 4),
('406', 4, 3400.00, 4),
('407', 4, 3600.00, 4),
('408', 4, 3700.00, 4),
('409', 4, 3800.00, 4),
('410', 4, 3900.00, 4);

-- Insert 10 unique 5-star rooms
INSERT INTO room5 (room_number, floor, price, star) VALUES
('501', 5, 6000.00, 5),
('502', 5, 6500.00, 5),
('503', 5, 7000.00, 5),
('504', 5, 6200.00, 5),
('505', 5, 6300.00, 5),
('506', 5, 6400.00, 5),
('507', 5, 6600.00, 5),
('508', 5, 6700.00, 5),
('509', 5, 6800.00, 5),
('510', 5, 6900.00, 5);

SELECT * FROM bookings5;
