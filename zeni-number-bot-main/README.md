# 🚀 ZENI NUMBER BOT

A complete Telegram bot for managing virtual phone numbers with Member and Admin panels.

## Features

### 👤 Member Panel
- 📞 **GET NUMBER** - Get instant virtual numbers for various services
- 🔍 **SEARCH NUMBER** - Search available numbers by service or country
- 🧑‍💼 **SUPPORT** - 24/7 customer support

### 👨‍💼 Admin Panel
- 📞 **Get Number** - Manage number distribution
- 🔍 **Search Number** - Search all numbers in database
- ➕ **Add Number** - Add new virtual numbers
- ➖ **Remove Number** - Remove expired or inactive numbers
- 📦 **Number Stock** - View inventory of all services
- 👥 **Active Numbers** - Monitor active user sessions
- 📊 **Statistics** - View bot statistics and analytics
- 📢 **Broadcast** - Send messages to all users
- ⚙️ **Service System** - Manage services (WhatsApp, Facebook, Telegram, TikTok, IMO)
- ⚙️ **API Settings** - Configure bot settings

## Supported Services

- 💬 **WhatsApp**
- 👍 **Facebook**
- ✈️ **Telegram**
- 🎵 **TikTok**
- 📱 **IMO**

## Installation

### Requirements
- Python 3.8+
- pip

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/sojibahmedniloy3003-tech/zeni-number-bot.git
cd zeni-number-bot
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your credentials
```

4. **Run the bot**
```bash
python main.py
```

## Configuration

### .env file
```env
TELEGRAM_BOT_TOKEN=your_token_here
ADMIN_ID=your_admin_id
DATABASE_URL=sqlite:///zeni_bot.db
```

## Database Structure

### Users Table
- Stores user information
- Tracks balance and VIP status
- Admin flag for access control

### Virtual Numbers Table
- Phone numbers with service type
- Status tracking (available/used/expired)
- Country and pricing information
- Assignment tracking

### Transactions Table
- All number purchases
- Transaction history
- Payment tracking

### Broadcasts Table
- Admin broadcast messages
- Delivery tracking

## Project Structure

```
zeni-number-bot/
├── config.py           # Configuration settings
├── database.py         # Database models and setup
├── keyboards.py        # Telegram keyboards and buttons
├── main.py             # Main bot entry point
├── requirements.txt    # Python dependencies
├── .env.example        # Environment template
├── handlers/
│   ├── member_handler.py    # Member panel handlers
│   └── admin_handler.py     # Admin panel handlers
└── README.md           # This file
```

## Usage

### For Members
1. Start the bot with `/start`
2. Click **📞 GET NUMBER** to get a virtual number
3. Select a service (WhatsApp, Facebook, etc.)
4. Choose a number and complete the transaction
5. Use **🔍 SEARCH NUMBER** to find specific numbers
6. Contact **🧑‍💼 SUPPORT** for help

### For Admins
1. Access admin panel with `/start` (if ADMIN_ID matches)
2. Use **📦 Number Stock** to check inventory
3. Use **➕ Add Number** to add new numbers
4. Use **📊 Statistics** to view analytics
5. Use **📢 Broadcast** to send announcements

## API Integration

### Add Numbers via Admin Panel
Format: `number | service | country | price`

Example:
```
+880123456789 | whatsapp | Bangladesh | 50
```

## Security Features

- Admin-only access to sensitive operations
- User authentication
- Transaction logging
- Balance tracking
- Database encryption ready

## Error Handling

- Insufficient balance warnings
- Number availability checks
- Service validation
- User data validation

## Future Enhancements

- Payment gateway integration
- Automated number provisioning
- SMS/OTP routing
- Advanced analytics
- Multi-language support
- API REST endpoints

## Contributing

Contributions are welcome! Please feel free to submit pull requests.

## License

This project is licensed under the MIT License.

## Support

For support, contact: support@zenibot.com

## Author

Created by: sojibahmedniloy3003-tech

---

⭐ If you find this project useful, please give it a star!
