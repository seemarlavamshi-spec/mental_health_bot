from transformers import pipeline

# Use multilingual sentiment model
emotion_detector = pipeline(
    "sentiment-analysis",
    model="nlptown/bert-base-multilingual-uncased-sentiment"
)

def detect_text_emotion(text):
    result = emotion_detector(text)[0]
    return result['label']
print(detect_text_emotion("I feel very anxious about exams"))
print(detect_text_emotion("I am happy today"))

