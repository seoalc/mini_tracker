from app.database.connection import get_connection

def get_total_clicks():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM clicks')
        total_clicks = cursor.fetchone()[0]
        return total_clicks
    finally:
        if conn is not None:
            conn.close()

def get_total_conversions():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM conversions')
        total_conversions = cursor.fetchone()[0]
        return total_conversions
    finally:
        if conn is not None:
            conn.close()

def get_conversions_count_by_event_type(event_type):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM conversions WHERE event_type = ?', (event_type,))
        count = cursor.fetchone()[0]
        return count
    finally:
        if conn is not None:
            conn.close()