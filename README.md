# 🧠 PocketFlow-Memory-Chatbot

Memory-enabled conversational AI built with PocketFlow.
Supports multi-turn interactions by maintaining chat history and generating context-aware responses using an LLM.

---

## 🚀 Features

* 💬 Multi-turn conversation
* 🧠 Memory (chat history)
* 🔄 Flow-based architecture (PocketFlow)
* 🤖 LLM-powered responses

---

## 🧱 Project Structure

PocketFlow-Memory-Chatbot/
│── main.py        # Chat flow and node logic
│── utils.py       # LLM API call
│── README.md

---

## ⚙️ Installation

### 1. Clone the repository

git clone https://github.com/your-username/PocketFlow-Memory-Chatbot.git
cd PocketFlow-Memory-Chatbot

### 2. Install dependencies

pip install openai pocketflow

### 3. Set API key

Windows:
setx OPENAI_API_KEY "your-api-key"

Mac/Linux:
export OPENAI_API_KEY="your-api-key"

---

## ▶️ Run the Project

python main.py

---

## 💡 How It Works

1. User enters a message
2. Message is stored in shared["messages"]
3. Full history is sent to LLM
4. LLM generates response
5. Response is stored back in memory
6. Flow repeats

---

## 🔄 Flow

User Input → Memory → LLM → Response → Memory → Repeat

---

## 🧠 Example

You: What is AI?
Bot: AI stands for Artificial Intelligence...

You: Give an example
Bot: One example is a chatbot...

---

## 🎯 Key Concept

shared["messages"].append({
"role": "user",
"content": user_input
})

---

## 🔥 Future Improvements

* Limit memory size
* Add UI (Streamlit)
* Add RAG
* Deploy online

---
