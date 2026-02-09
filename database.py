import sqlite3
from datetime import datetime
from unicodedata import name

DB_NAME = 'kind_social.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS feedback_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_input TEXT,
            ai_prediction TEXT,
            is_correct INTEGER,
            timestamp TEXT
            )
        ''')
    conn.commit()
    conn.close()

def insert_feedback(user_input, ai_prediction, is_correct):
    conn = get_connection()
    c = conn.cursor()
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute('''
        INSERT INTO feedback_logs (user_input, ai_prediction, is_correct, timestamp)
        VALUES (?, ?, ?, ?)
        ''', (user_input, ai_prediction, is_correct, current_time)
        )
    conn.commit()
    conn.close()

def fetch_recent_logs():
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT * FROM feedback_logs ORDER BY id DESC LIMIT 50')
    rows = c.fetchall()
    conn.close()
    return rows

def fetch_all_logs():
     conn = get_connection()
     c = conn.cursor()
     c.execute('SELECT * FROM feedback_logs ORDER BY id DESC')
     rows = c.fetchall()
     conn.close()
     return rows

if __name__ == "__main__":
        print("🛠️  STARTING DATABASE TEST...")
        init_db()
        insert_feedback("You dey whine me?", "Safe", 1)
        conn = get_connection()
        c = conn.cursor()
        c.execute('SELECT * FROM feedback_logs')
        rows = c.fetchall()
        conn.close()

        print(f"📊 Total Logs found: {len(rows)}")
        print(f"📝 Latest Log: {rows[-1]}")
