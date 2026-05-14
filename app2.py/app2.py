from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"


# ---------- DATABASE ----------
def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()


init_db()


# ---------- HOME / LOGIN PAGE ----------
@app.route('/')
def home():
    return render_template("login.html")


# ---------- REGISTER ----------
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect("users.db")
        cur = conn.cursor()

        try:
            cur.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            conn.commit()
            conn.close()

            return redirect(url_for('home'))

        except:
            conn.close()
            return "User already exists"

    return render_template("register.html")


# ---------- LOGIN ----------
@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cur.fetchone()
    conn.close()

    if user:
        session['user'] = username
        return redirect(url_for('chat_page'))

    return "Invalid username or password"


# ---------- CHAT PAGE ----------
@app.route('/chatpage')
def chat_page():
    if 'user' in session:
        return render_template("chat.html")

    return redirect(url_for('home'))


# ---------- CHATBOT ----------
@app.route('/chat', methods=['POST'])
def chat():

    msg = request.form.get("msg", "").lower()

    if "sad" in msg:
        emotion = "Sad"
        reply = "I'm here for you. Better days will come."

    elif "happy" in msg:
        emotion = "Happy"
        reply = "That's wonderful to hear!"

    elif "stress" in msg:
        emotion = "Stress"
        reply = "Take a deep breath and relax."

    elif "anxiety" in msg:
        emotion = "Anxiety"
        reply = "Try focusing on your breathing."

    else:
        emotion = "Neutral"
        reply = "Tell me more about your feelings."

    return jsonify({
        "emotion": emotion,
        "reply": reply
    })


# ---------- LOGOUT ----------
@app.route('/logout')
def logout():

    session.pop('user', None)
    return redirect(url_for('home'))


# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)