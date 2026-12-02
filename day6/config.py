import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "StudentConnect")
BOT_NAME = os.getenv("BOT_NAME", "ChatMate")