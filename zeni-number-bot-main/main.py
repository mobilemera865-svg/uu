import logging
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackQueryHandler
from config import BOT_TOKEN, ADMIN_ID
from handlers.member_handler import (
    member_start, get_number_start, search_number, support, 
    service_selected, back_to_menu
)
from handlers.admin_handler import (
    admin_start, admin_get_number, admin_add_number,
    admin_process_add_number, admin_number_stock, admin_active_numbers,
    admin_statistics, admin_back_to_menu
)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def main():
    """Start the bot."""
    updater = Updater(BOT_TOKEN, use_context=True)
    dispatcher = updater.dispatcher
    
    # Member Handlers
    dispatcher.add_handler(CommandHandler("start", member_start))
    dispatcher.add_handler(MessageHandler(Filters.regex(r"^📞 GET NUMBER$"), get_number_start))
    dispatcher.add_handler(MessageHandler(Filters.regex(r"^🔍 SEARCH NUMBER$"), search_number))
    dispatcher.add_handler(MessageHandler(Filters.regex(r"^🧑‍💼 SUPPORT$"), support))
    
    # Member Callback Handlers
    dispatcher.add_handler(CallbackQueryHandler(service_selected, pattern="^service_"))
    dispatcher.add_handler(CallbackQueryHandler(back_to_menu, pattern="^back_to_menu$"))
    
    # Admin Message Handlers
    dispatcher.add_handler(MessageHandler(
        Filters.regex(r"^📞 Get Number$") & Filters.user(ADMIN_ID),
        admin_get_number
    ))
    dispatcher.add_handler(MessageHandler(
        Filters.regex(r"^➕ Add Number$") & Filters.user(ADMIN_ID),
        admin_add_number
    ))
    dispatcher.add_handler(MessageHandler(
        Filters.regex(r"^📦 Number Stock$") & Filters.user(ADMIN_ID),
        admin_number_stock
    ))
    dispatcher.add_handler(MessageHandler(
        Filters.regex(r"^👥 Active Numbers$") & Filters.user(ADMIN_ID),
        admin_active_numbers
    ))
    dispatcher.add_handler(MessageHandler(
        Filters.regex(r"^📊 Statistics$") & Filters.user(ADMIN_ID),
        admin_statistics
    ))
    
    # Admin Callback Handlers
    dispatcher.add_handler(CallbackQueryHandler(admin_back_to_menu, pattern="^admin_back_to_menu$"))
    
    # Handle number addition
    dispatcher.add_handler(MessageHandler(
        Filters.text & Filters.user(ADMIN_ID),
        admin_process_add_number
    ))
    
    # Start the Bot
    updater.start_polling()
    logger.info("Bot started successfully!")
    updater.idle()

if __name__ == '__main__':
    main()