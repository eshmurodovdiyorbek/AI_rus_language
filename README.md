# AI rus_language
# 🇷🇺 Russian Mentor AI — Telegram Bot

**Russian Mentor AI** is an AI-powered Telegram bot designed to help users learn Russian through personalized guidance and interactive learning.

The bot adapts its teaching approach to the user's Russian language proficiency level and acts as a personal AI mentor, providing explanations, recommendations, grammar lessons, and practical exercises.

## 🎯 Project Goal

To create a simple, accessible, and interactive learning environment for people who want to improve their Russian language skills independently.

## ✨ Features

- 👤 User registration (first name and last name).
- 🌐 Uzbek and Russian interface languages.
- 📊 Russian language proficiency level selection.
- 🤖 AI-powered personal mentor using Groq API.
- 📚 Level-based grammar explanations and lessons.
- ✍️ Russian grammar and writing error correction.
- 📝 Interactive Russian language tests.
- 🎯 Level progression based on test results.
- 📈 Personal learning progress and test results.
- 💾 User data persistence.
- ⬅️ Back navigation and main menu.

## 🧠 Supported Language Levels

The bot uses the CEFR language proficiency framework.

| Level | Description |
|---|---|
| A1 | Beginner |
| A2 | Elementary |
| B1 | Intermediate |
| B2 | Upper-Intermediate |
| C1 | Advanced |

The AI adapts its explanations, vocabulary, grammar complexity, and communication style according to the user's selected proficiency level.

## 🛠 Technologies

- Python 3.12
- python-telegram-bot
- Groq API
- Async / Await
- Python-dotenv
- PicklePersistence

## 📁 Project Structure

```text
AI-russian-language/
│
├── bot/
│   ├── globals.py
│   ├── main.py
│   ├── services.py
│   └── AI_app.py
│
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

### File Descriptions

| File | Description |
|---|---|
| `globals.py` | Bot messages, buttons, language levels, and constants |
| `main.py` | Main application logic and bot handlers |
| `services.py` | Telegram keyboard interface and navigation |
| `AI_app.py` | Groq API integration and AI Mentor logic |
| `.env` | Environment variables and API credentials |
| `requirements.txt` | Python dependencies |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/USERNAME/AI-russian-language.git
```

```bash
cd AI-russian-language
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
TELEGRAM_TOKEN=your_telegram_bot_token
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

**Important:** Never upload your actual API keys or `.env` file to
