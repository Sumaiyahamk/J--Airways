CREATE DATABASE IF NOT EXISTS flight_booking;
USE flight_booking;

CREATE TABLE IF NOT EXISTS Airport (
    Airport_id VARCHAR(10) PRIMARY KEY,
    Airport_name VARCHAR(100) NOT NULL,
    Country_name VARCHAR(100) NOT NULL,
    Continent VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS Passenger (
    Passenger_id VARCHAR(50) PRIMARY KEY,
    First_name VARCHAR(100) NOT NULL,
    Last_name VARCHAR(100) NOT NULL,
    Gender VARCHAR(20) NOT NULL,
    Age INT NOT NULL,
    Nationality VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS Flight (
    Flight_id VARCHAR(20) PRIMARY KEY,
    Departure_date DATE NOT NULL,
    Arrival_airport VARCHAR(10) NOT NULL,
    Flight_status VARCHAR(50) NOT NULL,
    FOREIGN KEY (Arrival_airport) REFERENCES Airport(Airport_id)
);

CREATE TABLE IF NOT EXISTS Seat (
    Flight_id VARCHAR(20) NOT NULL,
    Seat_number VARCHAR(10) NOT NULL,
    PRIMARY KEY (Flight_id, Seat_number),
    FOREIGN KEY (Flight_id) REFERENCES Flight(Flight_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS Booking (
    Booking_id INT AUTO_INCREMENT PRIMARY KEY,
    Passenger_id VARCHAR(50) NOT NULL,
    Flight_id VARCHAR(20) NOT NULL,
    FOREIGN KEY (Passenger_id) REFERENCES Passenger(Passenger_id) ON DELETE CASCADE,
    FOREIGN KEY (Flight_id) REFERENCES Flight(Flight_id) ON DELETE CASCADE
);

INSERT IGNORE INTO Passenger (Passenger_id, First_name, Last_name, Gender, Age, Nationality)
VALUES
    ('P1001', 'Alice', 'Smith', 'Female', 29, 'Finland'),
    ('P1002', 'John', 'Doe', 'Male', 34, 'Sweden'),
    ('P1003', 'Emma', 'Johnson', 'Female', 41, 'Norway');