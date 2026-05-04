# 🧠 AI Mental Health Chatbot (Emotion-Aware LLM System)

## 📌 Overview

This project presents an end-to-end AI-powered mental wellness chatbot that detects user emotions from text and generates empathetic responses using a Large Language Model (LLM). The system is designed as a deployable software solution with GPU-ready inference, containerization, and scalable architecture.

---

## 🚀 Features

* 🔍 Emotion Detection using Transformer-based NLP model
* 💬 AI-generated empathetic responses using LLM
* 🌐 FastAPI backend with REST API
* 🎨 Interactive chat-based frontend
* 📦 Dockerized deployment
* ⚡ Optional GPU acceleration using NVIDIA Triton Inference Server
* 📊 Dataset-driven training and fine-tuning

---

## 🧠 System Architecture

```
Frontend (HTML/CSS/JS Chat UI)
        ↓
FastAPI Backend (API Layer)
        ↓
Emotion Detection Model (Hugging Face / Triton)
        ↓
LLM (OpenAI API)
```

---

## 📂 Tech Stack

* **Backend:** FastAPI (Python)
* **Frontend:** HTML, CSS, JavaScript
* **ML Model:** Hugging Face Transformers
* **LLM:** OpenAI API
* **Deployment:** Docker
* **Optimization (Optional):** NVIDIA Triton Inference Server
* **Dataset:** GoEmotions (Google)

---

## 📊 Dataset

* **Name:** GoEmotions Dataset
* **Source:** Kaggle / Hugging Face
* **Size:** >500MB
* **Purpose:** Emotion classification and fine-tuning

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/<your-username>/ai-mental-health-chatbot.git
cd ai-mental-health-chatbot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set API Key

```bash
setx OPENAI_API_KEY "your_api_key_here"
```

---

## ▶️ Run Application

```bash
uvicorn app:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

## 💬 API Endpoint

### POST `/chat`

#### Request:

```json
{
  "text": "I feel very stressed and tired"
}
```

#### Response:

```json
{
  "emotion": "sadness",
  "response": "I'm really sorry you're feeling this way..."
}
```

---

## 🐳 Docker Deployment

### Build Image

```bash
docker build -t mental-health-ai .
```

### Run Container

```bash
docker run -p 8000:8000 -e OPENAI_API_KEY=your_api_key_here mental-health-ai
```

---

## 📦 Export Docker Image

```bash
docker save -o mental-health-ai.tar mental-health-ai
```

---

## ⚡ Triton Integration (Optional)

The model can be exported to ONNX format and deployed using NVIDIA Triton Inference Server for GPU-accelerated inference and scalable serving.

---

## 📈 Results

* Accurate emotion classification from user input
* Context-aware empathetic responses
* Real-time API performance
* Scalable and portable deployment

---

## ⚠️ Disclaimer

This system is intended for **mental wellness support only** and is not a substitute for professional medical or psychological advice.

---

## 📌 Future Improvements

* Chat history & personalization
* Voice-based emotion detection
* Enhanced UI (React-based)
* Full Triton + TensorRT optimization
* Multi-language support

---

## 👩‍💻 Author

Developed as part of an academic project focusing on system design, implementation, and deployment of AI-based applications.

---
