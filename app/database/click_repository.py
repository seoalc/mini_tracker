from app.database.connection import get_connection

def save_click(click_id, offer_id, ip_address, user_agent, referer):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO clicks (click_id, offer_id, ip_address, user_agent, referer)
            VALUES (?, ?, ?, ?, ?)
        ''', (click_id, offer_id, ip_address, user_agent, referer))
        conn.commit()
    finally:
        if conn is not None:
            conn.close()

def get_clicks_limit(limit):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM clicks ORDER BY id DESC LIMIT ?
        ''', (limit,))
        rows = cursor.fetchall()
        return rows
    finally:
        if conn is not None:
            conn.close()

def get_by_click_id(click_id):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM clicks WHERE click_id = ?
        ''', (click_id,))
        row = cursor.fetchone()
        return row
    finally:
        if conn is not None:
            conn.close()