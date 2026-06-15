import sqlite3

DB_name = "database.db"

def init_db():
    with sqlite3.connect(DB_name) as conn:
        conn.execute('''
        CREATE TABLE IF NOT EXISTS urls (
                     id INTEGER PRIMARY KEY,
                     original_url TEXT NOT NULL,
                     short_code TEXT UNIQUE NOT NULL,
                     visit_count INTEGER DEFAULT 0
                     )
        ''')


def insert_url(original_url, short_code):
    with sqlite3.connect(DB_name) as conn:
        conn.execute('''
        INSERT INTO urls (orignal_url,short_code) VALUES
                     (?,?)
        ''',(original_url,short_code))

def get_url(short_code):
    with sqlite3.connect(DB_name) as conn:
        cur = conn.execute('SELECT * FROM urls WHERE short_code = ?',(short_code,))
        return cur.fetchone()
    
def increment_visit_count(short_code):
    with sqlite3.connect(DB_name) as conn:
        conn.execute('''
        UPDATE urls
        SET visit_count = visit_count+1
        WHERE short_code = ?
        ''',(short_code ,))

def get_all_urls():
    with sqlite3.connect(DB_name) as conn:
        cur = conn.execute('''
        SELECT original_url, short_code , visit_count FROM urls ORDER BY id ASC
        ''')
        return cur.fetchall()

def delete_url(short_code):
    with sqlite3.connect(DB_name) as conn:
        conn.execute('DELETE FROM urls WHERE short_code = ?',(short_code,))



