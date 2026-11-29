
from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DB = "firas_tube.db"

def connect_db():
    return sqlite3.connect(DB)

def init_db():
    with connect_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS videos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL
            )
        """)

@app.route("/")
def home():
    return jsonify({
        "platform": "FIRAS TUBE",
        "design": "COSMIC",
        "status": "ONLINE"
    })

@app.route("/api/videos", methods=["GET"])
def get_videos():
    with connect_db() as db:
        rows = db.execute(
            "SELECT id, title, author FROM videos"
        ).fetchall()

    return jsonify([
        {"id": r[0], "title": r[1], "author": r[2]}
        for r in rows
    ])

@app.route("/api/videos", methods=["POST"])
def add_video():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()
    author = data.get("author", "FIRAS STUDIO").strip()

    if not title:
        return jsonify({"error": "Title required"}), 400

    with connect_db() as db:
        cursor = db.execute(
            "INSERT INTO videos (title, author) VALUES (?, ?)",
            (title, author)
        )
        video_id = cursor.lastrowid

    return jsonify({
        "id": video_id,
        "title": title,
        "author": author
    }), 201

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)

