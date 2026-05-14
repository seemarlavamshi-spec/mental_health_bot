from flask import Flask, jsonify
import cv2
from deepface import DeepFace

app = Flask(__name__)

@app.route("/")
def home():
    return "Facial Emotion Detection Running"

@app.route("/detect")
def detect():
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()

    if ret:
        result = DeepFace.analyze(
            frame,
            actions=["emotion"],
            enforce_detection=False
        )
        emotion = result[0]["dominant_emotion"]
        return jsonify({"emotion": emotion})

    return jsonify({"emotion": "No Face Detected"})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
    app.run(debug=True, use_reloader=False)
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )