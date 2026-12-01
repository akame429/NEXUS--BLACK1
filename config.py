import os

# Set these in Render -> Environment. Never paste your bot token into GitHub.
BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://nexus-black1.onrender.com").strip().rstrip("/")
DATABASE_PATH = os.getenv("DATABASE_PATH", "nexus_black.db")
INIT_DATA_MAX_AGE = int(os.getenv("INIT_DATA_MAX_AGE", "86400"))
