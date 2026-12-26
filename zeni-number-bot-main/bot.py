import logging
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from config import BOT_TOKEN, ADMIN_ID
from database import get_db, User, VirtualNumber
from keyboards import get_member_main_keyboard, get_service_selection_keyboard, get_admin_main_keyboard

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def start(update, context):
    user = update.effective_user
    db = next(get_db())
    
    db_user = db.query(User).filter(User.telegram_id == user.id).first()
    if not db_user:
        db_user = User(
            telegram_id=user.id,
            username=user.username,
            first_name=user.first_name,
            last_name=user.last_name,
            is_admin=(user.id == ADMIN_ID)
        )
        db.add(db_user)
        db.commit()
    
    if user.id == ADMIN_ID:
        welcome_text = f"""
⚡ <b>ZENI NUMBER BOT - ADMIN PANEL</b>

👋 Welcome, Admin {user.first_name}!

Select an option below:
        """
        update.message.reply_text(welcome_text, parse_mode='HTML', reply_markup=get_admin_main_keyboard())
    else:
        welcome_text = f"""
⚡ <b>ZENI NUMBER BOT</b>

👋 Welcome, {user.first_name}!

📱 Get instant virtual numbers
✅ Free OTP VERIFICATION

Press <b>GET NUMBER</b> to start!
        """
        update.message.reply_text(welcome_text, parse_mode='HTML', reply_markup=get_member_main_keyboard())
    
    db.close()

def handle_message(update, context):
    text = update.message.text
    user_id = update.effective_user.id
    
    if user_id == ADMIN_ID:
        if text == "📞 Get Number":
            update.message.reply_text("Select service:", reply_markup=get_service_selection_keyboard())
        elif text == "📦 Number Stock":
            db = next(get_db())
            stock_text = "📦 <b>NUMBER STOCK</b>\n\n"
            for service, info in [{"name": "WhatsApp", "emoji": "💬"}, {"name": "Facebook", "emoji": "👍"}, {"name": "Telegram", "emoji": "✈️"}, {"name": "TikTok", "emoji": "🎵"}, {"name": "IMO", "emoji": "📱"}]:
                available = db.query(VirtualNumber).filter(VirtualNumber.status == "available").count()
                stock_text += f"{info['emoji']} {info['name']}: {available} available\n"
            update.message.reply_text(stock_text, parse_mode='HTML')
            db.close()
    else:
        if text == "📞 GET NUMBER":
            update.message.reply_text("Select service:", reply_markup=get_service_selection_keyboard())
        elif text == "🔍 SEARCH NUMBER":
            update.message.reply_text("Enter service name or number:")
        elif text == "🧑‍💼 SUPPORT":
            support_text = """
🧑‍💼 <b>SUPPORT</b>

📧 Email: support@zenibot.com
💬 Telegram: @zeni_support
⏰ Available 24/7
            """
            update.message.reply_text(support_text, parse_mode='HTML', reply_markup=get_member_main_keyboard())

def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dispatcher = updater.dispatcher
    
    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))
    
    updater.start_polling()
    logger.info("✅ Bot started!")
    updater.idle()

if __name__ == '__main__':
    main()
