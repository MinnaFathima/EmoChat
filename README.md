# 🎙 EmoChat - Emotion-Aware Chatbot

EmoChat is an **interactive chatbot** that detects user emotions in real-time using **NLP + ML + Sentiment Analysis**.  
It responds empathetically and even **speaks back** using text-to-speech.  

Built with **Streamlit**, EmoChat combines:  
- 🧠 **ML-based Emotion Detection** (Logistic Regression + TF-IDF)  
- 🧪 **VADER Sentiment Analysis**  
- 🔊 **Text-to-Speech (pyttsx3)**  
- 💬 **Interactive Web UI**  

---

## 📌 Features

- **Emotion Detection (ML)** → Classifies text into: *Happy, Sad, Angry, Neutral, Surprised*  
- **Sentiment Analysis (VADER)** → Detects Positive / Negative / Neutral sentiment  
- **Emotion-Aware Responses** → Bot replies change depending on emotion  
- **Calculator Support** → Can solve simple math expressions (`2+3*4`)  
- **Voice Output** → Responses are spoken using TTS  
- **Streamlit UI** → User-friendly web chat interface with chat history  

---

## 🛠️ Tech Stack

- **Python 3.8+**
- [Streamlit](https://streamlit.io/) – UI  
- [scikit-learn](https://scikit-learn.org/) – ML model (Logistic Regression + TF-IDF)  
- [VADER Sentiment](https://github.com/cjhutto/vaderSentiment) – Sentiment analysis  
- [pyttsx3](https://pyttsx3.readthedocs.io/) – Text-to-Speech  
- [pandas](https://pandas.pydata.org/) – Data handling  

---

## 📂 Project Structure

EmoChat/
├── emochat.py # Main Streamlit app
├── requirements.txt # Python dependencies
├── README.md # Documentation




---

## ▶️ How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/EmoChat.git
   cd EmoChat


2.  **Install dependencies**
    pip install -r requirements.txt

3. **Run the chatbot**
   streamlit run emochat.py
   
5. **Open the local URL shown in the terminal**
    (e.g., http://localhost:8501)


📜 License

This project is licensed under the MIT License.
