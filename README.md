# AI Knowledge Base

A local web application to upload documents and ask questions about them using the Gemini API.

## Features

- Upload PDF, DOCX, TXT, and Markdown files
- Ask questions about any document via Gemini AI
- Keep a history of conversations (rename, delete, continue)
- Search across documents and chats
- Dashboard with usage stats

## Requirements

- Python 3.10+
- A free [Gemini API key](https://aistudio.google.com/app/apikey)

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create your .env file
copy .env.example .env    # Windows
cp .env.example .env      # macOS / Linux

# Edit .env and fill in your SECRET_KEY and GEMINI_API_KEY

# 4. Run
python app.py
```

Open <http://127.0.0.1:5000> in your browser.

## Configuration

All settings are read from environment variables via `.env`:

| Variable | Description |
|---|---|
| `SECRET_KEY` | Long random string for signing sessions |
| `GEMINI_API_KEY` | Your Google AI Studio API key |
| `GEMINI_MODEL` | Model name (default: `gemini-2.5-flash`) |
| `FLASK_DEBUG` | Set to `1` for debug mode (local only) |

## Tech Stack

- **Backend:** Python + Flask (app-factory, blueprints, Flask-WTF CSRF, Flask-Login)
- **AI:** Gemini via `google-genai`
- **UI:** Tailwind CSS (CDN), Inter + JetBrains Mono fonts, Material Symbols icons
- **Database:** SQLite via SQLAlchemy

## Limits

- Max upload size: 20 MB
- Max PDF pages: 300
- Max text sent to AI per question: 30,000 characters
- AI questions: 20 per day / 5 per minute per user
