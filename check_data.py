import sqlite3

def check_data():
    # Connect to your SQLite database file
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()

    # Execute a query to select all data from the songs table
    c.execute("SELECT * FROM songs")

    # Fetch all rows and print them
    rows = c.fetchall()
    for row in rows:
        print(row)

    # Close the database connection
    conn.close()

check_data()
