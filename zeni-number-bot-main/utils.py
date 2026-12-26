"""
Image and logo utilities for ZENI NUMBER BOT
High-quality logos and service information
"""

LOGO_PATHS = {
    "whatsapp": "assets/logos/whatsapp.png",
    "facebook": "assets/logos/facebook.png",
    "telegram": "assets/logos/telegram.png",
    "tiktok": "assets/logos/tiktok.png",
    "imo": "assets/logos/imo.png",
}

SERVICE_INFO = {
    "whatsapp": {
        "name": "WhatsApp",
        "emoji": "💬",
        "description": "Get WhatsApp verification numbers",
        "color": "#25D366",
        "logo": LOGO_PATHS["whatsapp"]
    },
    "facebook": {
        "name": "Facebook",
        "emoji": "👍",
        "description": "Get Facebook verification numbers",
        "color": "#1877F2",
        "logo": LOGO_PATHS["facebook"]
    },
    "telegram": {
        "name": "Telegram",
        "emoji": "✈️",
        "description": "Get Telegram verification numbers",
        "color": "#0088CC",
        "logo": LOGO_PATHS["telegram"]
    },
    "tiktok": {
        "name": "TikTok",
        "emoji": "🎵",
        "description": "Get TikTok verification numbers",
        "color": "#000000",
        "logo": LOGO_PATHS["tiktok"]
    },
    "imo": {
        "name": "IMO",
        "emoji": "📱",
        "description": "Get IMO verification numbers",
        "color": "#00B4EF",
        "logo": LOGO_PATHS["imo"]
    },
}

def get_service_emoji(service: str) -> str:
    """Get emoji for service"""
    return SERVICE_INFO.get(service, {}).get("emoji", "📱")

def get_service_name(service: str) -> str:
    """Get name for service"""
    return SERVICE_INFO.get(service, {}).get("name", service)

def get_service_logo(service: str) -> str:
    """Get logo path for service"""
    return SERVICE_INFO.get(service, {}).get("logo", "")

def get_service_color(service: str) -> str:
    """Get brand color for service"""
    return SERVICE_INFO.get(service, {}).get("color", "#000000")
