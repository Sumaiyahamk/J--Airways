# Global Airline Booking Portal (`J--Airways`)

A Python, MySQL, and Streamlit web application built for the **Software Development** course. The portal enables airline check-in and customer service staff to safely search, register, update, and remove passenger records in a 3rd Normal Form (3NF) MySQL database.

## Team Members

* **Sumaiya Fardous**
* **Md Rafsan Jany Shad**
* **Othy Mony**

## Main Features

* **Search & View (Read):** Browse sample passenger records or search by Passenger ID, First Name, or Last Name.
* **Add Passenger (Create):** Register new passengers with input sanitization and validation rules.
* **Update Age (Update):** Modify an existing passenger's age with validation and row-existence checks.
* **Delete Passenger (Delete):** Remove a passenger record safely using parameterized SQL queries and transaction rollbacks.
* **Security & Reliability:** Uses `.env` environment variables for credentials, parameterized `%s` SQL queries to prevent SQL injection, separate `validation.py` business rules, and structured error logging.

## Project Structure

```text
J--Airways/
├── app.py               # Streamlit user interface (4 CRUD tabs + error handling)
├── crud.py              # Parameterized MySQL CRUD operations with rollback/cleanup
├── database.py          # MySQL connection helper using python-dotenv
├── validation.py        # Standalone input validation rules and constants
├── test_validation.py   # Automated pytest unit tests for validation rules
├── test_crud.py         # Automated pytest integration test using flight_booking_test
├── schema.sql           # MySQL DDL script to recreate the flight_booking database
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
└── .gitignore           # Excludes .env, .venv/, and __pycache__/
```

## Database Setup

1. Ensure **MySQL Server** is running locally.
2. Open **MySQL Workbench**, open `schema.sql`, and execute the script to create the `flight_booking` database, its normalized tables (`Airport`, `Passenger`, `Flight`, `Seat`, `Booking`), and sample records.
3. *(Optional, for running integration tests)* Create an isolated test schema in MySQL Workbench:

   ```sql
   CREATE DATABASE flight_booking_test;
   USE flight_booking_test;
   CREATE TABLE flight_booking_test.Passenger LIKE flight_booking.Passenger;
   ```

## Installation & Configuration

1. Clone the repository and open the project folder:

   ```bash
   git clone https://github.com/Sumaiyahamk/J--Airways.git
   cd J--Airways
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the root folder with your local MySQL credentials (never commit `.env` to Git):

   ```env
   db_host=localhost
   db_user=root
   db_password=YOUR_MYSQL_PASSWORD
   db_database=flight_booking
   ```

## Running the Application & Tests

* **Launch the Streamlit Web App:**

  ```bash
  python -m streamlit run app.py
  ```

* **Run Automated Unit & Integration Tests:**

  ```bash
  pytest -v
  ```

* **Run Code Quality Linter:**

  ```bash
  ruff check
  ```