from telegram.ext import Application, CommandHandler, ContextTypes
from telegram import Update

BOT_TOKEN = "8376186992:AAEu-Xc4yoX9iae0BmUnKnNsNaGVaN-bChI"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("البوت يعمل بدون Updater ✅")

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("RUNNING...")
app.run_polling()
