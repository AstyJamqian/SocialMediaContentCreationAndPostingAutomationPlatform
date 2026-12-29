import os

class Config:
    TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
    GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")

    # Пустые поля для X (Twitter), чтобы программа не падала
    X_BEARER_TOKEN = ""
    X_API_KEY = ""
    X_API_KEY_SECRET = ""
    X_ACCESS_TOKEN = ""
    X_ACCESS_TOKEN_SECRET = ""

    YOUTUBE_API_KEY = ""
    YOUTUBE_CLIENT_SECRETS_FILE = ""
