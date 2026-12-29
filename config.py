import os

class Config:
    TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
    GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
    YOUTUBE_API_KEY = ""
    YOUTUBE_CLIENT_SECRETS_FILE = ""
