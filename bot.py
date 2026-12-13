from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = 9020730697:AAFmrce9Pz1dKtNT27IaFOsEKK3rlYlAem8



async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✂️ KIROM BARBERSHOP\n\n"
        "Witaj 👋\n\n"
        "Twoja karta lojalnościowa.\n\n"
        "⭐ Punkty: 0\n"
        "✂️ Wizyty: 0"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.run_polling()
