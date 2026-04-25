import mysql.connector

def get_db_connection():
    """Establish connection to MySQL database"""
    return mysql.connector.connect(
        host="localhost",
        user="root",  # Change if you set a password
        password="",   # Add password if you set one in XAMPP
        database="coral_db"
    )

def save_prediction(image_path, prediction, confidence, name, country, temperature):
    """Save prediction and user details into the database"""
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""INSERT INTO predictions 
                      (image_path, prediction, confidence, name, country, temperature) 
                      VALUES (%s, %s, %s, %s, %s, %s)""",
                   (image_path, prediction, confidence, name, country, temperature))

    conn.commit()
    conn.close()
