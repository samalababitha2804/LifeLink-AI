from database import get_connection

def add_hospital(name, contact, location):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO hospitals
    (hospital_name,contact,location)
    VALUES (?,?,?)
    """,(name,contact,location))

    conn.commit()
    conn.close()


def add_blood_request(
    hospital_name,
    blood_group,
    units_needed,
    emergency_level,
    location
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO blood_requests
    (hospital_name,blood_group,units_needed,emergency_level,location)
    VALUES (?,?,?,?,?)
    """,
    (
        hospital_name,
        blood_group,
        units_needed,
        emergency_level,
        location
    ))

    conn.commit()
    conn.close()