import sqlite3

def clear_database():
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()
    c.execute("DELETE FROM songs")
    conn.commit()
    conn.close()
    print("All records deleted from the database.")

clear_database()
