from telegram import Update, ParseMode
from telegram.ext import CallbackContext
from database import SessionLocal, User, VirtualNumber, Transaction
from keyboards import get_admin_main_keyboard, get_admin_service_selection_keyboard, get_back_admin_button
from config import SERVICES, ADMIN_ID
from datetime import datetime

async def admin_start(update: Update, context: CallbackContext):
    """Handle admin panel start"""
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("❌ You don't have admin access!")
        return
    
    welcome_text = f"""
⚡ <b>ZENI NUMBER BOT - ADMIN PANEL</b>

👋 Welcome, Admin!

Select an option below:
    """
    
    await update.message.reply_text(
        welcome_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_main_keyboard()
    )

async def admin_get_number(update: Update, context: CallbackContext):
    """Admin get number"""
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Admin access required!")
        return
    
    text = "Select a service to get numbers:"
    await update.message.reply_text(
        text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_service_selection_keyboard()
    )

async def admin_add_number(update: Update, context: CallbackContext):
    """Admin add new number"""
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Admin access required!")
        return
    
    add_text = """
➕ <b>ADD NEW NUMBER</b>

Format:
<code>number | service | country | price</code>

Example:
<code>+880123456789 | whatsapp | Bangladesh | 50</code>

Services: whatsapp, facebook, telegram, tiktok, imo
    """
    
    await update.message.reply_text(
        add_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_back_admin_button()
    )
    context.user_data["add_mode"] = True

async def admin_process_add_number(update: Update, context: CallbackContext):
    """Process adding new number"""
    if not context.user_data.get("add_mode"):
        return
    
    try:
        parts = update.message.text.split("|")
        phone_number = parts[0].strip()
        service = parts[1].strip().lower()
        country = parts[2].strip()
        price = float(parts[3].strip())
        
        db = SessionLocal()
        existing = db.query(VirtualNumber).filter(VirtualNumber.phone_number == phone_number).first()
        
        if existing:
            await update.message.reply_text("❌ This number already exists!")
            db.close()
            return
        
        new_number = VirtualNumber(
            phone_number=phone_number,
            service=service,
            country=country,
            price=price,
            status="available"
        )
        
        db.add(new_number)
        db.commit()
        
        await update.message.reply_text(
            f"""
✅ <b>NUMBER ADDED SUCCESSFULLY!</b>

📱 Number: {phone_number}
🔧 Service: {SERVICES.get(service, {}).get('name', service)}
💰 Price: {price} TK
🌍 Country: {country}
            """,
            parse_mode=ParseMode.HTML,
            reply_markup=get_admin_main_keyboard()
        )
        
        context.user_data["add_mode"] = False
        db.close()
        
    except Exception as e:
        await update.message.reply_text(f"❌ Error: Invalid format!\n{str(e)}")

async def admin_number_stock(update: Update, context: CallbackContext):
    """Show number stock"""
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Admin access required!")
        return
    
    db = SessionLocal()
    
    stock_text = "📦 <b>NUMBER STOCK</b>\n\n"
    
    for service in SERVICES.keys():
        available = db.query(VirtualNumber).filter(
            (VirtualNumber.service == service) &
            (VirtualNumber.status == "available")
        ).count()
        
        used = db.query(VirtualNumber).filter(
            (VirtualNumber.service == service) &
            (VirtualNumber.status == "used")
        ).count()
        
        stock_text += f"{SERVICES[service]['emoji']} {SERVICES[service]['name']}: {available} available, {used} used\n"
    
    await update.message.reply_text(
        stock_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_main_keyboard()
    )
    db.close()

async def admin_active_numbers(update: Update, context: CallbackContext):
    """Show active users with numbers"""
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Admin access required!")
        return
    
    db = SessionLocal()
    
    active_text = "👥 <b>ACTIVE NUMBERS</b>\n\n"
    
    numbers = db.query(VirtualNumber).filter(VirtualNumber.status == "used").all()
    
    if not numbers:
        active_text += "No active numbers"
    else:
        for num in numbers:
            user = db.query(User).filter(User.telegram_id == num.assigned_to).first()
            active_text += f"""
📱 {num.phone_number}
👤 User: {user.first_name if user else 'Unknown'}
🔧 Service: {SERVICES.get(num.service, {}).get('name', num.service)}
            """
    
    await update.message.reply_text(
        active_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_main_keyboard()
    )
    db.close()

async def admin_statistics(update: Update, context: CallbackContext):
    """Show statistics"""
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Admin access required!")
        return
    
    db = SessionLocal()
    
    total_users = db.query(User).count()
    total_numbers = db.query(VirtualNumber).count()
    available_numbers = db.query(VirtualNumber).filter(VirtualNumber.status == "available").count()
    total_transactions = db.query(Transaction).count()
    
    today_transactions = db.query(Transaction).filter(
        Transaction.created_at >= datetime.now().replace(hour=0, minute=0, second=0)
    ).count()
    
    stats_text = f"""
📊 <b>STATISTICS</b>

👥 Total Users: {total_users}
📱 Total Numbers: {total_numbers}
✅ Available: {available_numbers}
💰 Total Transactions: {total_transactions}
📈 Today's Transactions: {today_transactions}
    """
    
    await update.message.reply_text(
        stats_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_main_keyboard()
    )
    db.close()

async def admin_back_to_menu(update: Update, context: CallbackContext):
    """Go back to admin menu"""
    query = update.callback_query
    await query.answer()
    
    welcome_text = """
⚡ <b>ZENI NUMBER BOT - ADMIN PANEL</b>

👋 Welcome, Admin!

Select an option below:
    """
    
    await query.edit_message_text(
        welcome_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_main_keyboard()
    )