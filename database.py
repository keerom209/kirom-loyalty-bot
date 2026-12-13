import sqlite3

DB = "kirom.db"

def connect():
    return sqlite3.connect(DB)

def create_table():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS clients (
        user_id INTEGER PRIMARY KEY,
        name TEXT,
        points INTEGER DEFAULT 0,
        visits INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()

def add_client(user_id, name):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT OR IGNORE INTO clients (user_id, name) VALUES (?, ?)",
        (user_id, name)
    )

    conn.commit()
    conn.close()

def get_client(user_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM clients WHERE user_id = ?",
        (user_id,)
    )

    result = cur.fetchone()

    conn.close()
    return result
