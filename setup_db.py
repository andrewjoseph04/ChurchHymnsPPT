import sqlite3

def setup_database():
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS songs
                 (id INTEGER PRIMARY KEY, title TEXT, lyrics TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS prayers
                 (id INTEGER PRIMARY KEY, title TEXT, lyrics TEXT)''')
    conn.commit()
    conn.close()
    print("Tables Created")
setup_database()
