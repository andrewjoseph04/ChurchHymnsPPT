import sqlite3
from docx import Document

def setup_database():
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS songs
                 (id INTEGER PRIMARY KEY, title TEXT, lyrics TEXT)''')
    conn.commit()
    conn.close()

def song_exists(title):
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM songs WHERE title=?", (title,))
    count = c.fetchone()[0]
    conn.close()
    print(f"Checking if '{title}' exists: {count > 0}")
    return count > 0

def insert_song(title, lyrics):
    if not song_exists(title):
        conn = sqlite3.connect('songs.db')
        c = conn.cursor()
        c.execute("INSERT INTO songs (title, lyrics) VALUES (?, ?)", (title, lyrics))
        conn.commit()
        conn.close()
        print(f"Inserted: {title}")

def extract_songs_from_docx(docx_path):
    document = Document(docx_path)
    current_title = None
    current_lyrics = []
    extracted_count = 0
    inserted_count = 0

    for para in document.paragraphs:
        if para.text.strip() == "":
            continue
        if para.style.name.startswith('Heading'):
            if current_title and current_lyrics:
                extracted_count += 1
                if not song_exists(current_title):
                    insert_song(current_title, "\n".join(current_lyrics))
                    inserted_count += 1
            current_title = para.text.strip()
            current_lyrics = []
        else:
            current_lyrics.append(para.text.strip())

    if current_title and current_lyrics:
        extracted_count += 1
        if not song_exists(current_title):
            insert_song(current_title, "\n".join(current_lyrics))
            inserted_count += 1

    print(f"Extracted {extracted_count} songs from the word document.")
    print(f"Inserted {inserted_count} songs into the database.")

# Setup database and extract songs from your Word document
setup_database()
extract_songs_from_docx('hymns.docx.docx')

# import sqlite3
# from docx import Document
#
# def setup_database():
#     conn = sqlite3.connect('songs.db')
#     c = conn.cursor()
#     c.execute('''CREATE TABLE IF NOT EXISTS songs
#                  (id INTEGER PRIMARY KEY, title TEXT, lyrics TEXT)''')
#     conn.commit()
#     conn.close()
#
# def insert_song(title, lyrics):
#     conn = sqlite3.connect('songs.db')
#     c = conn.cursor()
#     c.execute("INSERT INTO songs (title, lyrics) VALUES (?, ?)", (title, lyrics))
#     conn.commit()
#     conn.close()
#
# def extract_songs_from_docx(docx_path):
#     document = Document(docx_path)
#     current_title = None
#     current_lyrics = []
#     for para in document.paragraphs:
#         if para.text.strip() == "":
#             continue
#         if para.style.name.startswith('Heading'):
#             if current_title and current_lyrics:
#                 insert_song(current_title, "\n".join(current_lyrics))
#             current_title = para.text.strip()
#             current_lyrics = []
#         else:
#             current_lyrics.append(para.text.strip())
#     if current_title and current_lyrics:
#         insert_song(current_title, "\n".join(current_lyrics))
#
# # Setup database and extract songs from your Word document
# setup_database()
# extract_songs_from_docx('hymns.docx.docx')
