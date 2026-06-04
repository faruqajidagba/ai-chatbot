# Nova — AI Chatbot 🤖

A simple conversational AI chatbot built with Python and powered by **Google Gemini**. This project demonstrates how to integrate a large language model (LLM) API into a Python application, manage multi-turn conversation history, and build a clean command-line interface.

Built by [Faruq Ajidagba](https://github.com/faruqajidagba)

---

## Features

- 💬 **Multi-turn conversation** — Nova remembers what you said earlier in the session
- 🧠 **Powered by Google Gemini 1.5 Flash** — a fast, free-tier-friendly LLM
- 🎭 **Customizable persona** — change Nova's name and personality in one place
- 🔄 **Session reset** — clear conversation history without restarting the program
- 📜 **History viewer** — print the full conversation at any time
- ⚠️ **Graceful error handling** — handles bad API keys, network issues, and Ctrl+C cleanly

---

## How it works

```
You type a message
       ↓
Python sends it to Google Gemini API (along with conversation history)
       ↓
Gemini generates a response based on the full context
       ↓
Nova prints the response
       ↓
Repeat — the chatbot "remembers" the whole conversation
```

This is the core idea behind how AI assistants like ChatGPT work: each message is sent with all the previous messages so the model has context.

---

## Getting started

### 1. Clone the repo

```bash
git clone https://github.com/faruqajidagba/ai-chatbot
cd ai-chatbot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get a free Gemini API key

1. Go to [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Sign in with a Google account
3. Click **Create API key**
4. Copy the key

### 4. Add your API key

**Option A — Set an environment variable (recommended):**

```bash
# Windows
set GEMINI_API_KEY=your_key_here

# Mac / Linux
export GEMINI_API_KEY=your_key_here
```

**Option B — Edit the file directly:**

Open `chatbot.py` and replace `YOUR_API_KEY_HERE` with your key on line 15.

### 5. Run the chatbot

```bash
python chatbot.py
```

---

## Usage

```
=======================================================
        Nova — AI Chatbot  |  Built by Faruq Ajidagba
=======================================================
  Commands:
    'quit' or 'exit'  — End the chat
    'reset'           — Clear conversation history
    'history'         — Show conversation so far
=======================================================

You: Hi Nova! What can you do?

Nova: Hi there! I'm Nova, your friendly AI assistant. I can answer
questions, explain concepts, help you brainstorm ideas, assist with
writing, and much more. What would you like to explore today?

You: Can you explain what an API is?

Nova: Sure! An API (Application Programming Interface) is basically
a messenger between two software programs...
```

---

## Customizing Nova

Open `chatbot.py` and find the `SYSTEM_PROMPT` variable near the top. You can change Nova's name, personality, and area of focus:

```python
SYSTEM_PROMPT = """You are a friendly and helpful AI assistant named Nova.
You give clear, concise answers and explain technical topics in simple terms.
If you don't know something, you say so honestly instead of guessing."""
```

For example, you could make Nova a coding tutor, a creative writing helper, or a study buddy.

---

## Project structure

```
ai-chatbot/
├── chatbot.py        # Main chatbot application
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## What I learned

- How to use a generative AI API (Google Gemini) in Python
- How large language models handle conversation context (chat history)
- How to structure a Python class for a real-world application
- How to handle user input, errors, and edge cases gracefully
- How environment variables keep API keys out of source code

---

## Future improvements

- [ ] Add a web UI using Flask or Streamlit
- [ ] Save conversation history to a file
- [ ] Let the user choose from different AI personas at startup
- [ ] Add voice input/output support
- [ ] Fine-tune responses with few-shot examples in the system prompt

---

## Tech stack

| Tool | Purpose |
|------|---------|
| Python 3.8+ | Core language |
| Google Gemini API | AI language model |
| google-generativeai | Official Python SDK |

---

## License

MIT License — free to use, modify, and share.
