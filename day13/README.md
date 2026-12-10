# SmartChat – AI-Powered Chatbot

## Project Overview
SmartChat is an AI-powered chatbot developed using Python, FastAPI, Google Gemini API, and SQLite. It provides intelligent responses, maintains conversation history, and displays responses through a simple web interface.

## Features
- AI-generated responses using Google Gemini API.
- System prompts for controlling chatbot behaviour.
- Conversation history using SQLite.
- Streaming responses for real-time interaction.
- Rule-based fallback when the Gemini API is unavailable.
- Session-based conversations.
- Simple and responsive web interface.
- Error handling for API failures.

## Technologies Used
- Python
- FastAPI
- Google Gemini API
- Google GenAI SDK
- SQLite
- HTML
- CSS
- JavaScript
- python-dotenv

## Project Structure
```text
day13/
│
├── static/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── main.py
├── database.py
├── gemini_service.py
├── fallback.py
└── README.md
```

## Installation

1. Clone the repository.
2. Navigate to the day13 folder.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Gemini API key:

```env
GEMINI