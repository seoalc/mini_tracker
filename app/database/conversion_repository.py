import sqlite3

from app.database.connection import get_connection
from app.core.exceptions import DuplicateConversionError

def save_conversion(click_id, event_type):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO conversions (click_id, event_type)
            VALUES (?, ?)
        ''', (click_id, event_type))
        conn.commit()
    except sqlite3.IntegrityError as e:
        if "UNIQUE constraint failed" in str(e):
            raise DuplicateConversionError(
                f"Conversion for click_id '{click_id}' and event_type '{event_type}' already exists."
            ) from e
        else:
            raise        
    finally:
        if conn is not None:
            conn.close()

def get_conversions_limit(limit):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM conversions ORDER BY id DESC LIMIT ?
        ''', (limit,))
        rows = cursor.fetchall()
        return rows
    finally:
        if conn is not None:
            conn.close()

def get_conversions_by_click_id(click_id):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM conversions WHERE click_id = ? ORDER BY id DESC
        ''', (click_id,))
        row = cursor.fetchall()
        return row
    finally:
        if conn is not None:
            conn.close()