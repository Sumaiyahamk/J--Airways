from database import connect_db
from validation import MAX_AGE, MIN_AGE, validate_passenger, validate_text


def add_passenger(passenger_id, first_name, last_name, gender, age, nationality):
    passenger_id, first_name, last_name, gender, age, nationality = validate_passenger(
        passenger_id, first_name, last_name, gender, age, nationality
    )

    conn = connect_db()
    cursor = conn.cursor()
    try:
        sql = """
        INSERT INTO Passenger (Passenger_id, First_name, Last_name, Gender, Age, Nationality)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (passenger_id, first_name, last_name, gender, age, nationality))
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def get_passengers(limit=20):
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
    finally:
        cursor.close()
        conn.close()


def search_passengers(search_term, limit=50):
    cleaned_term = validate_text(search_term, "Search term", 100)
    conn = connect_db()
    cursor = conn.cursor()
    try:
        sql = """
        SELECT Passenger_id, First_name, Last_name, Gender, Age, Nationality
        FROM Passenger
        WHERE Passenger_id = %s OR First_name LIKE %s OR Last_name LIKE %s
        LIMIT %s
        """
        like_pattern = f"%{cleaned_term}%"
        cursor.execute(sql, (cleaned_term, like_pattern, like_pattern, limit))
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()


def update_passenger(passenger_id, age):
    cleaned_id = validate_text(passenger_id, "Passenger ID", 50)
    if type(age) is not int or age < MIN_AGE or age > MAX_AGE:
        raise ValueError(
            f"Age must be a whole number between {MIN_AGE} and {MAX_AGE}."
        )

    conn = connect_db()
    cursor = conn.cursor()
    try:
        sql = """
        UPDATE Passenger
        SET Age = %s
        WHERE Passenger_id = %s
        """
        cursor.execute(sql, (age, cleaned_id))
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