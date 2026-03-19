from flask import Flask, request, redirect, jsonify, render_template
import sqlite3
import string
import random

app = Flask(__name__)

BASE_URL = "http://localhost:5000/"

# -------------------------
# Database Setup
# -------------------------
def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_url TEXT NOT NULL,
            short_code TEXT UNIQUE NOT NULL
        )
    """)

    conn.commit()
    conn.close()

init_db()

# -------------------------
# Generate Short Code
# -------------------------
def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


# -------------------------
# API: Create Short URL
# -------------------------
@app.route('/shorten', methods=['POST'])
def shorten_url():

    data = request.json
    original_url = data.get("url")

    if not original_url:
        return jsonify({"error": "URL required"}), 400

    short_code = generate_short_code()

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO urls (original_url, short_code) VALUES (?, ?)",
        (original_url, short_code)
    )

    conn.commit()
    conn.close()

    short_url = BASE_URL + short_code

    return jsonify({
        "short_url": short_url
    })


# -------------------------
# Redirect Route
# -------------------------
@app.route('/<short_code>')
def redirect_url(short_code):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT original_url FROM urls WHERE short_code=?",
        (short_code,)
    )

    result = cursor.fetchone()
    conn.close()

    if result:
        return redirect(result[0])
    else:
        return "URL not found", 404


# -------------------------
# Frontend Page
# -------------------------
@app.route('/')
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)