from flask import Flask, render_template, request, send_file
import sqlite3
from docx import Document
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

app = Flask(__name__)


def setup_database():
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS songs
                 (id INTEGER PRIMARY KEY, title TEXT, lyrics TEXT)''')
    conn.commit()
    conn.close()


def fetch_all_songs():
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()
    c.execute("SELECT title FROM songs")
    songs = [row[0] for row in c.fetchall()]
    conn.close()
    return songs


def song_exists(title):
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM songs WHERE title=?", (title,))
    count = c.fetchone()[0]
    conn.close()
    return count > 0


def insert_song(title, lyrics):
    if not song_exists(title):
        conn = sqlite3.connect('songs.db')
        c = conn.cursor()
        c.execute("INSERT INTO songs (title, lyrics) VALUES (?, ?)", (title, lyrics))
        conn.commit()
        conn.close()


def extract_songs_from_docx(docx_path):
    document = Document(docx_path)
    current_title = None
    current_lyrics = []
    for para in document.paragraphs:
        if para.text.strip() == "":
            continue
        if para.style.name.startswith('Heading'):
            if current_title and current_lyrics:
                if not song_exists(current_title):
                    insert_song(current_title, "\n".join(current_lyrics))
            current_title = para.text.strip()
            current_lyrics = []
        else:
            current_lyrics.append(para.text.strip())
    if current_title and current_lyrics:
        if not song_exists(current_title):
            insert_song(current_title, "\n".join(current_lyrics))


@app.route('/')
def index():
    extract_songs_from_docx('hymns.docx.docx')  # Extract songs on each page load
    songs = fetch_all_songs()
    return render_template('index.html', songs=songs)


@app.route('/generate', methods=['POST'])
def generate():
    selected_songs = request.form.getlist('songs')
    ppt_path = create_ppt(selected_songs)
    return send_file(ppt_path, as_attachment=True)


def fetch_song(title):
    conn = sqlite3.connect('songs.db')
    c = conn.cursor()
    c.execute("SELECT lyrics FROM songs WHERE title=?", (title,))
    lyrics = c.fetchone()
    conn.close()
    return lyrics[0] if lyrics else None


def create_ppt(selected_songs):
    prs = Presentation()

    # Add the first blank slide
    blank_slide_layout = prs.slide_layouts[6]
    blank_slide = prs.slides.add_slide(blank_slide_layout)
    blank_fill = blank_slide.background.fill
    blank_fill.solid()
    blank_fill.fore_color.rgb = RGBColor(255, 255, 255)

    for title in selected_songs:
        if title == "none":
            continue  # Skip "None" selections

        lyrics = fetch_song(title)
        if lyrics:
            paragraphs = lyrics.split('\n')
            for i in range(0, len(paragraphs), 4):
                slide_layout = prs.slide_layouts[6]
                slide = prs.slides.add_slide(slide_layout)
                background = slide.background
                fill = background.fill
                fill.solid()
                fill.fore_color.rgb = RGBColor(0, 0, 0)
                text_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(7))
                tf = text_box.text_frame
                tf.word_wrap = True
                for line in paragraphs[i:i + 4]:
                    p = tf.add_paragraph()
                    p.text = line
                    p.font.name = 'Century'
                    p.font.size = Pt(48)
                    p.font.color.rgb = RGBColor(255, 255, 0)
                    p.alignment = PP_ALIGN.CENTER

            # Add blank slide after each song
            blank_slide = prs.slides.add_slide(blank_slide_layout)
            blank_fill = blank_slide.background.fill
            blank_fill.solid()
            blank_fill.fore_color.rgb = RGBColor(255, 255, 255)

    # Add the final blank slide
    blank_slide = prs.slides.add_slide(blank_slide_layout)
    blank_fill = blank_slide.background.fill
    blank_fill.solid()
    blank_fill.fore_color.rgb = RGBColor(255, 255, 255)

    prs.save('choir_ppt.pptx')
    return 'choir_ppt.pptx'


if __name__ == '__main__':
    setup_database()
    app.run(debug=True)