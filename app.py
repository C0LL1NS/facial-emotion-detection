from flask import Flask, render_template, request
import sqlite3
import os
from datetime import datetime
from PIL import Image

app = Flask(__name__)

# Create uploads folder if it doesn't exist
if not os.path.exists("uploads"):
    os.makedirs("uploads")

# ---------------------
# EMOTION DETECTION (FAKE for now)
# ---------------------
def detect_emotion(image_path):
    """
    This is a simple placeholder for the real model.
    You can later replace it with a real prediction using TensorFlow/Keras.
    """
    # For now, we’ll just pretend based on image filename
    if "sad" in image_path.lower():
        return "You are frowning. Why are you sad?"
    elif "happy" in image_path.lower():
        return "You look happy. Keep smiling!"
    elif "angry" in image_path.lower():
        return "You seem angry. Take a deep breath!"
    else:
        return "I can’t quite tell, but you look great today!"

# ---------------------
# DATABASE SETUP
# ---------------------
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    email TEXT,
                    image_filename TEXT,
                    emotion TEXT,
                    date_uploaded TEXT
                )''')
    conn.commit()
    conn.close()

init_db()  # create table automatically

# ---------------------
# ROUTES
# ---------------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    email = request.form["email"]
    image = request.files["image"]

    # Save image to uploads folder
    image_filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{image.filename}"
    image_path = os.path.join("uploads", image_filename)
    image.save(image_path)

    # Detect emotion (fake for now)
    emotion_result = detect_emotion(image.filename)

    # Save to database
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO users (name, email, image_filename, emotion, date_uploaded) VALUES (?, ?, ?, ?, ?)",
              (name, email, image_filename, emotion_result, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

    # Show result
    return f"<h2>{emotion_result}</h2><p>Thanks {name}, your data has been saved successfully!</p>"

# ---------------------
# RUN APP
# ---------------------
if __name__ == "__main__":
    app.run(debug=True)
