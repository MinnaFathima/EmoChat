import streamlit as st
import random
import re
import pyttsx3
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
import pandas as pd

# -----------------------------
# VADER Sentiment Detection
# -----------------------------
def detect_sentiment_vader(user_input):
    analyzer = SentimentIntensityAnalyzer()
    scores = analyzer.polarity_scores(user_input)
    compound = scores['compound']
    if compound >= 0.05:
        return "positive"
    elif compound <= -0.05:
        return "negative"
    else:
        return "neutral"

# -----------------------------
# ML-based Emotion Detection
# -----------------------------
# Sample dataset (replace with a bigger one if needed)
data = pd.DataFrame({
    'text': [
        "I am so happy today!", "I feel terrible", "This is amazing", "I am really angry",
        "I feel so sad", "Excited for the day", "I am so tired", "This is boring", 
        "I can't believe it!", "I'm feeling good", "I'm so mad right now!", "I feel awful"
    ],
    'emotion': ['happy', 'sad', 'happy', 'angry', 'sad', 'happy', 'neutral', 'neutral', 'surprised', 'happy', 'angry', 'sad']
})

X = data['text']
y = data['emotion']
model = make_pipeline(TfidfVectorizer(), LogisticRegression())
model.fit(X, y)

def detect_emotion_ml(user_input):
    return model.predict([user_input])[0]

# -----------------------------
# Chatbot Responses
# -----------------------------
emotion_based_responses = {
    "happy": [
        "I'm glad to hear that! 😊",
        "That's wonderful!",
        "Yay! You're feeling great!"
    ],
    "sad": [
        "I'm here for you. Things will get better. 💙",
        "That sounds tough. Sending you positive vibes.",
        "I hope your day improves soon."
    ],
    "angry": [
        "I'm sorry you're feeling that way. Take a deep breath. 😌",
        "Let's try to calm down, everything will be okay.",
        "I understand you're frustrated. Want to talk about it?"
    ],
    "neutral": [
        "I see. Want to talk more about it?",
        "Okay, I'm listening.",
        "Got it. Let me know how I can help!"
    ],
    "surprised": [
        "Wow, that’s unexpected!",
        "That’s interesting, tell me more!",
        "I can sense your surprise. What happened?"
    ],
    "default": [
        "Can you tell me more?",
        "Interesting... go on.",
        "Let's talk about it."
    ]
}

def generate_response(user_input, emotion):
    user_input = user_input.lower()
    if re.search(r"\d+[+\-*/]\d+", user_input):
        try:
            result = eval(user_input)
            return f"The result of {user_input} is {result}"
        except:
            return "Hmm, I couldn't calculate that."

    responses = emotion_based_responses.get(emotion, emotion_based_responses["default"])
    return random.choice(responses)

# -----------------------------
# Text-to-Speech
# -----------------------------
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1)
    engine.say(text)
    engine.runAndWait()

# -----------------------------
# Streamlit UI Setup
# -----------------------------
st.set_page_config(page_title="EmoChat - Emotion Voice Bot", layout="centered")
st.title("🎙 EmoChat: Emotion-Sensitive Voice Chatbot")
st.markdown("Type something and EmoChat will respond with emotion and speech!")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for chat in st.session_state.messages:
    if chat["role"] == "user":
        st.markdown(f"**You:** {chat['text']}")
    elif chat["role"] == "emotion_ml":
        st.markdown(f"🧠 **ML Predicted Emotion:** `{chat['text']}`")
    elif chat["role"] == "sentiment_vader":
        st.markdown(f"🧪 **VADER Sentiment:** `{chat['text']}`")
    elif chat["role"] == "bot":
        st.markdown(f"**EmoChat:** {chat['text']}")

# Input form
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Your message:", key="input")
    send = st.form_submit_button("Send")

if send and user_input:
    st.session_state.messages.append({"role": "user", "text": user_input})

    # Get emotion and sentiment
    emotion_ml = detect_emotion_ml(user_input)
    sentiment_vader = detect_sentiment_vader(user_input)

    st.session_state.messages.append({"role": "emotion_ml", "text": emotion_ml.capitalize()})
    st.session_state.messages.append({"role": "sentiment_vader", "text": sentiment_vader.capitalize()})

    # Prefer ML emotion
    emotion = emotion_ml

    # Generate response
    bot_response = generate_response(user_input, emotion)
    st.session_state.messages.append({"role": "bot", "text": bot_response})

    # Speak it
    speak(bot_response)

    # Refresh
    st.rerun()
