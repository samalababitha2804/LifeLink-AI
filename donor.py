from database import get_connection

def add_donor(name, blood_group, age, phone, location, availability):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO donors
    (name,blood_group,age,phone,location,availability)
    VALUES (?,?,?,?,?,?)
    """,
    (name,blood_group,age,phone,location,availability))

    conn.commit()
    conn.close()


def get_donors():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM donors")

    data = cursor.fetchall()

    conn.close()

    return data


def find_matching_donors(blood_group):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM donors
    WHERE blood_group=? AND availability='Available'
    """,(blood_group,))

    data = cursor.fetchall()

    conn.close()

    return data


def save_response(donor_name, request_id, response):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO donor_responses
    (donor_name,request_id,response)
    VALUES (?,?,?)
    """,
    (donor_name,request_id,response))

    conn.commit()
    conn.close()


def get_responses():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT donor_name,request_id,response
    FROM donor_responses
    """)

    data = cursor.fetchall()

    conn.close()

    return data