import sqlite3

def insert_song(title, lyrics):
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()
    c.execute("INSERT INTO songs (title, lyrics) VALUES (?, ?)", (title, lyrics))
    conn.commit()
    conn.close()

# Example usage
#insert_song('Entrance Hymn', 'These are the lyrics for the entrance hymn...')
#insert_song('Holy Spirit Song', 'These are the lyrics for the holy spirit song...')
