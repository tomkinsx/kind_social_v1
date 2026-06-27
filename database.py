import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg2.connect(os.getenv("DATABASE_URL"))


def init_db():
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute('''
                    CREATE TABLE IF NOT EXISTS feedback_logs (
                        id SERIAL PRIMARY KEY,
                        user_input TEXT NOT NULL,
                        ai_prediction TEXT NOT NULL,
                        is_correct BOOLEAN NOT NULL,
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                print("✅ Database initialized successfully!")
    except Exception as e:
        print(f"Error initializing database: {e}")

def insert_feedback(user_input, ai_prediction, is_correct):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute('''
                    INSERT INTO feedback_logs (user_input, ai_prediction, is_correct)
                    VALUES (%s, %s, %s)
                ''', (user_input, ai_prediction, is_correct))
                conn.commit()
    except Exception as e:
        print(f"❌ Error inserting feedback: {e}")

def fetch_recent_logs():
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT * FROM feedback_logs 
                    ORDER BY id DESC 
                    LIMIT 50
                """)
                rows = cur.fetchall()
                return rows
    except Exception as e:
        print(f"Error fetching logs: {e}")
        return []

def fetch_all_logs():
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM feedback_logs ORDER BY id ASC")
                rows = cur.fetchall()
                return rows
    except Exception as e:
        print(f"❌ Error fetching all logs: {e}")
        return []
