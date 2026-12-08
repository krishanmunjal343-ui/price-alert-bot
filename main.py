
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛍️ Myntra Deal Alert Bot Ready!\n\n"
        "Myntra product link bhejiye.\n"
        "Bot aapka link receive karega."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛍️ Myntra Deal Alert Bot\n"
        "/start - Start bot\n"
        "/help - Help\n"
        "Product link bhejkar shuru karein."
    )

async def receive_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    link = update.message.text.strip()

    if "myntra.com" in link.lower():
        await update.message.reply_text(
            "✅ Myntra link received!\n"
            "Automatic price tracking setup agle step mein hoga."
        )
    else:
        await update.message.reply_text(
            "Kripya Myntra product link bhejein."
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN missing")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_link))
    app.run_polling()

if __name__ == "__main__":
    main()
  
