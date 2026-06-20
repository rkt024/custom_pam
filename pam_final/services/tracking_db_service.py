import sqlite3
import datetime
from config import TRACKING_DB_PATH

def get_tracking_connection():
    return sqlite3.connect(TRACKING_DB_PATH)

def init_tracking_db():
    with get_tracking_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_checked_rows (
                reference_no TEXT,
                checked_at TEXT,
                checked_by TEXT,
                PRIMARY KEY (reference_no, checked_by)
            )
        ''')
        try:
            cursor.execute('''
                INSERT OR IGNORE INTO user_checked_rows (reference_no, checked_at, checked_by)
                SELECT reference_no, checked_at, checked_by FROM checked_rows
            ''')
        except:
            pass
            
        conn.commit()

def mark_as_checked(ref, username):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with get_tracking_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO user_checked_rows (reference_no, checked_at, checked_by)
            VALUES (?, ?, ?)
        ''', (str(ref), timestamp, username))
        conn.commit()

def unmark_as_checked(ref, username):
    with get_tracking_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM user_checked_rows WHERE reference_no = ? AND checked_by = ?', (str(ref), username))
        conn.commit()

def get_checked_refs(username):
    with get_tracking_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT reference_no FROM user_checked_rows WHERE checked_by = ?", (username,))
        return {row[0] for row in cursor.fetchall()}
