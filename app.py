from flask import Flask, render_template, request, redirect, session, flash, jsonify
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"


# Create database automatically
def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()


# Home
@app.route("/")
def home():
    return redirect("/login")


# Register
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cur = conn.cursor()

        try:
            cur.execute(
                "INSERT INTO users(username,password) VALUES (?,?)",
                (username, password)
            )
            conn.commit()
            flash("Registration Successful")
            return redirect("/login")

        except:
            flash("Username already exists")

        conn.close()

    return render_template("register.html")


# Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cur.fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/chatpage")
        else:
            flash("Invalid Login")

    return render_template("login.html")


# Chat Page
@app.route("/chatpage")
def chatpage():

    if "user" in session:
        return render_template("chat.html", username=session["user"])

    return redirect("/login")


# Chatbot
@app.route("/chat", methods=["POST"])
def chat():

    msg = request.form["msg"].lower()

    if "sad" in msg:
        emotion = "Sad"
        reply = "I'm here for you."

    elif "happy" in msg:
        emotion = "Happy"
        reply = "That's great!"

    elif "stress" in msg:
        emotion = "Stress"
        reply = "Focus on one small next step."

    else:
        emotion = "Neutral"
        reply = "Tell me more."

    return jsonify({
        "emotion": emotion,
        "reply": reply
    })


# Logout
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")


# Run App
if __name__ == "__main__":
    init_db()
    app.run(debug=True)