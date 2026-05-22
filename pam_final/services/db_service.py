import sqlite3
import datetime
from config import DB_PATH

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS offices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS office_emails (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                office_name TEXT NOT NULL,
                email TEXT NOT NULL,
                UNIQUE(office_name, email)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS email_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                office_name TEXT,
                receivers TEXT,
                cc TEXT,
                subject TEXT,
                body TEXT,
                timestamp TEXT
            )
        ''')
        conn.commit()

def get_all_offices():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM offices ORDER BY name")
        return [row[0] for row in cursor.fetchall()]

def get_emails_for_office(office_name):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT email FROM office_emails WHERE office_name = ?", (office_name,))
        return [row[0] for row in cursor.fetchall()]

def add_office(office_name):
    if not office_name:
        return
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT OR IGNORE INTO offices (name) VALUES (?)", (office_name,))
        conn.commit()

def add_office_email(office_name, email):
    if not office_name or not email:
        return
    email = email.strip()
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT OR IGNORE INTO office_emails (office_name, email) VALUES (?, ?)", (office_name, email))
        conn.commit()

def log_email(office_name, receivers, cc, subject, body):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO email_logs (office_name, receivers, cc, subject, body, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (office_name, receivers, cc, subject, body, timestamp))
        conn.commit()

def get_email_logs():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, office_name, receivers, cc, subject, body, timestamp FROM email_logs ORDER BY id DESC")
        return cursor.fetchall()

