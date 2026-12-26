from telegram import ReplyKeyboardMarkup, KeyboardButton

# MEMBER KEYBOARDS
def get_member_main_keyboard():
    keyboard = [
        [KeyboardButton("📞 GET NUMBER")],
        [KeyboardButton("🔍 SEARCH NUMBER")],
        [KeyboardButton("🧑‍💼 SUPPORT")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def get_service_selection_keyboard():
    keyboard = [
        [KeyboardButton("💬 WhatsApp")],
        [KeyboardButton("👍 Facebook")],
        [KeyboardButton("✈️ Telegram")],
        [KeyboardButton("🎵 TikTok")],
        [KeyboardButton("📱 IMO")],
        [KeyboardButton("⬅️ BACK")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)

def get_back_button():
    keyboard = [[KeyboardButton("⬅️ BACK")]]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# ADMIN KEYBOARDS
def get_admin_main_keyboard():
    keyboard = [
        [KeyboardButton("📞 Get Number"), KeyboardButton("🔍 Search Number")],
        [KeyboardButton("➕ Add Number"), KeyboardButton("➖ Remove Number")],
        [KeyboardButton("📦 Number Stock"), KeyboardButton("👥 Active Numbers")],
        [KeyboardButton("📊 Statistics"), KeyboardButton("📢 Broadcast")],
        [KeyboardButton("⚙️ Service System"), KeyboardButton("⚙️ API Settings")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def get_admin_service_selection_keyboard():
    keyboard = [
        [KeyboardButton("💬 WhatsApp")],
        [KeyboardButton("👍 Facebook")],
        [KeyboardButton("✈️ Telegram")],
        [KeyboardButton("🎵 TikTok")],
        [KeyboardButton("📱 IMO")],
        [KeyboardButton("⬅️ BACK")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)
