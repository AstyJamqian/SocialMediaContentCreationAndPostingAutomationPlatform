import json
import os
import requests
import logging
import time

class LLMVideoAssistant:
    def __init__(self, api_key=None):
        self.logger = logging.getLogger(__name__)
        self.api_key = api_key or os.environ.get("GROQ_API_KEY")
        self.endpoint = "https://api.groq.com/openai/v1/chat/completions"
        
        logging.basicConfig(level=logging.INFO)
        
        self.error_patterns = [
            "An unexpected error occurred",
            "Please try again later"
        ]
    
    def _post_request(self, data, max_retries=3):
        # Отключаем генерацию видео-скриптов, чтобы не тратить время и не требовать лишние API-ключи
        return None

    def generate_keywords(self, caption, max_keywords=5):
        return []

    def validate_media(self, caption, video_candidates):
        return []

    def finalize_caption(self, caption, chosen_videos, keywords):
        return None

    def generate_video_script(self, instagram_caption: str) -> str:
        self.logger.info("Video script generation skipped (Telegram text mode)")
        return None
