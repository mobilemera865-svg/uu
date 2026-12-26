import os
from dotenv import load_dotenv

load_dotenv()

# Bot Configuration
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "8645384705:AAH2Zz58hxy-pz8vF9xzaA5ApwcF2tCu_so")
ADMIN_ID = int(os.getenv("ADMIN_ID", "8069902198"))
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///zeni_bot.db")

# Bot Settings
BOT_NAME = "ZENI NUMBER BOT"
BOT_USERNAME = "zeni_number_bot"

# Services
SERVICES = {
    "whatsapp": {"name": "WhatsApp", "emoji": "💬"},
    "facebook": {"name": "Facebook", "emoji": "👍"},
    "telegram": {"name": "Telegram", "emoji": "✈️"},
    "tiktok": {"name": "TikTok", "emoji": "🎵"},
    "imo": {"name": "IMO", "emoji": "📱"},
}

# Currency
CURRENCY = "TK"
