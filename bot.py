from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
from config import TOKEN
import database

database.create_table()

waiting_for_name = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    client = database.get_client(user_id)

    if client:
        await update.message.reply_text(
            f"✂️ KIROM BARBERSHOP\n\n"
            f"Witaj {client[1]} 👋\n\n"
            f"⭐ Punkty: {client[2]}\n"
            f"✂️ Wizyty: {client[3]}"
        )
    else:
        waiting_for_name[user_id] = True
        await update.message.reply_text(
            "✂️ KIROM BARBERSHOP\n\n"
            "Witaj 👋\n\n"
            "Podaj swoje imię, aby stworzyć kartę lojalnościową:"
        )


async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if waiting_for_name.get(user_id):
        name = update.message.text

        database.add_client(user_id, name)

        waiting_for_name[user_id] = False

        await update.message.reply_text(
            f"✅ Karta utworzona!\n\n"
            f"Witaj {name} 👋\n\n"
            f"⭐ Punkty: 0\n"
            f"✂️ Wizyty: 0\n\n"
            f"Zbieraj punkty podczas wizyt w KIROM BARBERSHOP."
        )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_name))

app.run_polling()
