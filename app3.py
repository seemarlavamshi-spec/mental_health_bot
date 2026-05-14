from flask import Flask, render_template, request, jsonify
from models.text_emotion import detect_text_emotion
from models.face_emotion import detect_face_emotion
from models.chatbot import generate_response
from database import db, User, Session, EmotionLog

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mental_health.db'
db.init_app(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    user_input = request.form.get('text')
    emotion_text = detect_text_emotion(user_input)

    # Optional: facial emotion detection
    # image_file = request.files.get('face')
    # emotion_face = detect_face_emotion(image_file)

    response = generate_response(emotion_text)

    # Save to DB
    new_log = EmotionLog(emotion=emotion_text, confidence=0.9)
    db.session.add(new_log)
    db.session.commit()

    return jsonify({"emotion": emotion_text, "response": response})

if __name__ == '__main__':
    app.run(debug=True)
