import logging
from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext

# Your contacts database (can be replaced with a real database)
CONTACTS = {
    "john": "9876543210",
    "jane": "8765432109",
    "raj": "7654321098"
}

# Enable logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    level=logging.INFO)
logger = logging.getLogger(__name__)

def start(update: Update, context: CallbackContext) -> None:
    """Send a message when the command /start is issued."""
    update.message.reply_text(
        'Hi! I can find mobile numbers by name. '
        'Just send me a name to search.'
    )

def search_contact(update: Update, context: CallbackContext) -> None:
    """Search for a contact by name."""
    name = update.message.text.lower().strip()
    if name in CONTACTS:
        update.message.reply_text(f"{name.title()}: {CONTACTS[name]}")
    else:
        update.message.reply_text("Contact not found. Try another name.")

def main() -> None:
    """Start the bot."""
    # Replace 'YOUR_TOKEN' with your bot's token
    updater = Updater("8201900107:AAEIrwVGI3mhb3vXbHdLfQ908ESKiCzb0nk", use_context=True)

    # Get the dispatcher to register handlers
    dispatcher = updater.dispatcher

    # Register command and message handlers
    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, search_contact))

    # Start the Bot
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
