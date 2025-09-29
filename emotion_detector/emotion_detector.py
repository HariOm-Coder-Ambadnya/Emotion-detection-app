import random

# Dummy Watson NLP emotion detection simulation
def emotion_predictor(text):
    if not text.strip():
        return {"status": 400, "error": "Input text cannot be blank"}

    # Example emotions
    emotions = ["Happy", "Sad", "Angry", "Fear", "Surprise", "Disgust"]
    
    # Simulate emotion detection
    predicted_emotion = random.choice(emotions)
    
    # Output format
    return {
        "status": 200,
        "input_text": text,
        "predicted_emotion": predicted_emotion
    }
