
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

videos = [
    {
        "id": 1,
        "title": "Welcome to FIRAS TUBE",
        "author": "FIRAS STUDIO",
        "views": 0
    }
]

@app.route("/")
def home():
    return jsonify({
        "platform": "FIRAS TUBE",
        "version": "1.0",
        "status": "ONLINE",
        "message": "Welcome to the Cosmic Universe!"
    })

@app.route("/api/videos", methods=["GET"])
def get_videos():
    return jsonify(videos)

@app.route("/api/videos", methods=["POST"])
def add_video():
    data = request.get_json(silent=True) or {}

    title = data.get("title", "").strip()

    if not title:
        return jsonify({"error": "Title required"}), 400

    video = {
        "id": len(videos) + 1,
        "title": title,
        "author": "FIRAS STUDIO",
        "views": 0
    }

    videos.append(video)

    return jsonify(video), 201

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
