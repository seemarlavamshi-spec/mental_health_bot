import cv2
import numpy as np
from tensorflow.keras.models import load_model

model = load_model("face_emotion_model.h5")
emotion_labels = ['Angry','Happy','Sad','Neutral']

def detect_face_emotion(image_file):
    img = cv2.imdecode(np.frombuffer(image_file.read(), np.uint8), cv2.IMREAD_COLOR)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, (48,48)) / 255.0
    reshaped = np.reshape(resized, (1,48,48,1))
    prediction = model.predict(reshaped)
    return emotion_labels[np.argmax(prediction)]
