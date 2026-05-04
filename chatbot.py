def generate_response(user_text, emotion):
    responses = {
        "sadness": "I'm really sorry you're feeling this way. You're not alone—do you want to talk about what's been bothering you?",
        "anger": "It sounds like something really frustrating happened. Want to tell me more about it?",
        "fear": "That sounds overwhelming. I'm here with you—what's making you feel this way?",
        "joy": "That's wonderful to hear! 😊 What made you feel this happy?",
        "neutral": "I’m here for you. Tell me more about what’s on your mind.",
        "surprise": "Oh, that sounds unexpected! How are you feeling about it?",
        "disgust": "That must have been really unpleasant. Do you want to share more?"
    }

    return responses.get(emotion, "I'm here to listen. Tell me more.")