from database import connect_db
from validation import MAX_AGE, MAX_NAME_LENGTH, MIN_AGE, validate_passenger, validate_text


def add_passenger(passenger_id, first_name, last_name, gender, age, nationality):
    """Validate and insert a new passenger record into the Passenger table."""
    # Validate and sanitize all fields before opening a database connection.
    passenger_id, first_name, last_name, gender, age, nationality = validate_passenger(
        passenger_id, first_name, last_name, gender, age, nationality
    )

    conn = connect_db()
    cursor = conn.cursor()
    try:
        # Use parameterized %s placeholders to prevent SQL injection.
        sql = """
        INSERT INTO Passenger (Passenger_id, First_name, Last_name, Gender, Age, Nationality)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(
            sql, (passenger_id, first_name, last_name, gender, age, nationality)
        )
        conn.commit()
    except Exception:
        # Roll back partial changes if inserting or committing fails.
        conn.rollback()
        raise
    finally:
        # Always close cursor and connection to prevent resource leaks.
        cursor.close()
        conn.close()


def get_passenger_by_id(passenger_id):
    """Fetch a single passenger record by exact Passenger ID."""
    cleaned_id = validate_text(passenger_id, "Passenger ID", 50)
    conn = connect_db()
    cursor = conn.cursor()
    try:
        sql = """
        SELECT Passenger_id, First_name, Last_name, Gender, Age, Nationality
        FROM Passenger
        WHERE Passenger_id = %s
        """
        cursor.execute(sql, (cleaned_id,))
        row = cursor.fetchone()
        if row is None:
            raise ValueError("Passenger ID not found.")
        return row
    except Exception:
        # Roll back any open transaction state before re-raising.
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def get_passengers(limit=20):
    """Retrieve a limited list of passenger records for browsing."""
    conn = connect_db()
    cursor = conn.cursor()
    try:
        sql = """
        SELECT Passenger_id, First_name, Last_name, Gender, Age, Nationality
        FROM Passenger
        LIMIT %s
        """
        cursor.execute(sql, (limit,))
        return cursor.fetchall()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def search_passengers(search_term, limit=50):
    """Search passengers by exact Passenger ID or partial First/Last Name."""
    cleaned_term = validate_text(search_term, "Search term", 100)
    conn = connect_db()
    cursor = conn.cursor()
    try:
        # Match exact Passenger ID or partial First Name / Last Name using %s parameters.
        sql = """
        SELECT Passenger_id, First_name, Last_name, Gender, Age, Nationality
        FROM Passenger
        WHERE Passenger_id = %s
           OR First_name LIKE %s
           OR Last_name LIKE %s
        LIMIT %s
        """
        like_pattern = f"%{cleaned_term}%"
        cursor.execute(sql, (cleaned_term, like_pattern, like_pattern, limit))
        return cursor.fetchall()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def update_passenger(
    passenger_id,
    age,
    first_name=None,
    last_name=None,
    gender=None,
    nationality=None,
):
    """Update passenger details (supports updating age only or all editable fields)."""
    cleaned_id = validate_text(passenger_id, "Passenger ID", 50)

    # Reject booleans (subclass of int), non-ints, and out-of-range ages.
    if type(age) is not int or age < MIN_AGE or age > MAX_AGE:
        raise ValueError(
            f"Age must be a whole number between {MIN_AGE} and {MAX_AGE}."
        )

    conn = connect_db()
    cursor = conn.cursor()
    try:
        # Preserve existing text/gender fields when only age is supplied.
        if (
            first_name is None
            and last_name is None
            and gender is None
            and nationality is None
        ):
            sql = """
            UPDATE Passenger
            SET Age = %s
            WHERE Passenger_id = %s
            """
            params = (age, cleaned_id)
        else:
            # Validate all editable profile fields before running the multi-column update.
            cleaned_first = validate_text(first_name, "First name", MAX_NAME_LENGTH)
            cleaned_last = validate_text(last_name, "Last name", MAX_NAME_LENGTH)
            cleaned_gender = validate_text(gender, "Gender", 20)
            cleaned_nationality = validate_text(
                nationality, "Nationality", MAX_NAME_LENGTH
            )
            sql = """
            UPDATE Passenger
            SET First_name = %s,
                Last_name = %s,
                Gender = %s,
                Age = %s,
                Nationality = %s
            WHERE Passenger_id = %s
            """
            params = (
                cleaned_first,
                cleaned_last,
                cleaned_gender,
                age,
                cleaned_nationality,
                cleaned_id,
            )

        cursor.execute(sql, params)
        # MySQL returns rowcount == 0 when no row matches the ID; surface as ValueError.
        if cursor.rowcount == 0:
            raise ValueError("Passenger ID not found.")
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def delete_passenger(passenger_id):
    """Delete a passenger record by exact Passenger ID."""
    cleaned_id = validate_text(passenger_id, "Passenger ID", 50)

    conn = connect_db()
    cursor = conn.cursor()
    try:
        sql = "DELETE FROM Passenger WHERE Passenger_id = %s"
        cursor.execute(sql, (cleaned_id,))
        if cursor.rowcount == 0:
            raise ValueError("Passenger ID not found.")
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()