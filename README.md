## Zoro Chat Automation Bot
Zoro is a Python-based desktop automation system that integrates UI automation with Large Language Model (LLM) capabilities. It reads selected chat text from the screen, generates intelligent responses using Groq-hosted LLaMA models, and automatically sends replies back into the chat interface.
This project demonstrates practical usage of Python automation, API integration, and real-world workflow engineering.

## Tech Stack

- Python 3.12
- PyAutoGUI (UI automation)
- Pyperclip (clipboard handling)
- Groq API (LLM inference)
- python-dotenv (environment management)

## 📁 Project Structure
Zoro/
│
├── src/
│ ├── main.py  (run this file)
│ ├── auto_reply.py (Core automation logic)
│ ├── client.py  (Groq API client setup)
│
├── .env {Stores API keys (not pushed to GitHub)}
├── .gitignore  (Ignores venv, env, cache files)
├── requirements.txt  (Project dependencies)
├── README.md  (Project documentation)
├── venv/  (Virtual environment)

## How It Works
1) User selects text in a chat window
2) PyAutoGUI captures selected text from screen
3) Clipboard stores extracted text
4) Text is sent to Groq LLM (LLaMA 3 model)
5) AI generates a short Hinglish response (≤10 words, witty tone)
6) Response is copied and automatically pasted
7) Message is sent to chat window

## Future Improvements

- Replace hardcoded screen coordinates with a dynamic config system
- Add proper logging for debugging and execution tracking
- Improve error handling for UI failures and clipboard issues
- Add conversation memory (context from last N messages)
- Support multiple LLM providers (Groq, OpenAI, local models)
- Build a simple dashboard (Streamlit) to control the bot
- Add start/stop hotkeys for real-time control
- Improve prompt engineering for more consistent responses

## Author
Dhruv Kandwal — B.Tech CSE (AI/DS)