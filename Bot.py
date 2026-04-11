import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler

TOKEN = TOKEN = "8614906840:AAGob1iKzaXdQuoVd2EePWBBhTUE4G7k_h8"


logging.basicConfig(level=logging.INFO)

PHONE, CODE = range(2)
user_data_store = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Entrez votre numéro de téléphone :")
    return PHONE

async def get_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    phone = update.message.text
    user_id = update.message.from_user.id
    user_data_store[user_id] = {"phone": phone}
    await update.message.reply_text("✅ Numéro reçu! Entrez votre code :")
    return CODE

async def get_code(update: Update, context: ContextTypes.DEFAULT_TYPE):
    code = update.message.text
    if code.isdigit() and len(code) == 6:
        await update.message.reply_text("✅ Vérifié! Bienvenue 🎉")
        return ConversationHandler.END
    else:
        await update.message.reply_text("❌ Code invalide. Réessayez :")
        return CODE

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ Annulé.")
    return ConversationHandler.END

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_phone)],
            CODE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_code)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    app.add_handler(conv)
    print("🤖 Bot démarré!")
    app.run_polling()

if __name__ == "__main__":
    main()
