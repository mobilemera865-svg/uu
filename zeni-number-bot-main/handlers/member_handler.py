from telegram import Update, ParseMode, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import CallbackContext, ConversationHandler
from database import SessionLocal, User, VirtualNumber
from keyboards import get_member_main_keyboard, get_service_selection_keyboard, get_back_button
from config import SERVICES

# States
GET_NUMBER, SEARCH_NUMBER, SELECT_SERVICE = range(3)

async def member_start(update: Update, context: CallbackContext):
    """Handle member /start command"""
    user = update.effective_user
    db = SessionLocal()
    
    db_user = db.query(User).filter(User.telegram_id == user.id).first()
    if not db_user:
        db_user = User(
            telegram_id=user.id,
            username=user.username,
            first_name=user.first_name,
            last_name=user.last_name
        )
        db.add(db_user)
        db.commit()
    
    welcome_text = f"""
⚡ <b>ZENI NUMBER BOT</b>

👋 Welcome, <b>{user.first_name}</b>!

📱 Get instant virtual numbers
✅ Free OTP VERIFICATION

Press <b>GET NUMBER</b> to start!
    """
    
    await update.message.reply_text(
        welcome_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_member_main_keyboard()
    )
    db.close()

async def get_number_start(update: Update, context: CallbackContext):
    """Start get number process"""
    text = """<b>GET NUMBER</b>

Select a service:    """
    
    await update.message.reply_text(
        text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_service_selection_keyboard()
    )
    return SELECT_SERVICE

async def search_number(update: Update, context: CallbackContext):
    """Search for available numbers"""
    await update.message.reply_text(
        "🔍 <b>SEARCH NUMBER</b>\n\nEnter service name or phone number to search:",
        parse_mode=ParseMode.HTML
    )
    return SEARCH_NUMBER

async def support(update: Update, context: CallbackContext):
    """Show support information"""
    support_text = """
🧑‍💼 <b>SUPPORT</b>

📧 Email: support@zenibot.com
💬 Telegram: @zeni_support
⏰ Available 24/7

How can we help you?
    """
    
    await update.message.reply_text(
        support_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_member_main_keyboard()
    )

async def service_selected(update: Update, context: CallbackContext):
    """Handle service selection"""
    query = update.callback_query
    await query.answer()
    
    service = query.data.split("_")[1]
    context.user_data["service"] = service
    
    db = SessionLocal()
    numbers = db.query(VirtualNumber).filter(
        (VirtualNumber.service == service) &
        (VirtualNumber.status == "available")
    ).limit(5).all()
    
    if not numbers:
        await query.edit_message_text(
            f"❌ No {SERVICES.get(service, {}).get('name', service)} numbers available now!",
            reply_markup=get_back_button()
        )
        db.close()
        return
    
    text = f"<b>{SERVICES.get(service, {}).get('name', service)} Numbers Available:</b>\n\n"
    for num in numbers:
        text += f"📱 {num.phone_number} - {num.price} TK\n"
    
    text += "\n💰 Select a number to get it!"
    
    keyboard = [[InlineKeyboardButton(num.phone_number, callback_data=f"get_{num.id}")] for num in numbers]
    keyboard.append(get_back_button().inline_keyboard[0])
    
    await query.edit_message_text(
        text,
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )
    db.close()

async def back_to_menu(update: Update, context: CallbackContext):
    """Go back to main menu"""
    query = update.callback_query
    await query.answer()
    
    welcome_text = f"""
⚡ <b>ZENI NUMBER BOT</b>

👋 Welcome, <b>{query.from_user.first_name}</b>!

📱 Get instant virtual numbers
✅ Free OTP VERIFICATION
    """
    
    await query.edit_message_text(
        welcome_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_member_main_keyboard()
    )