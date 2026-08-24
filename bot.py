import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8903331458:AAExm3HggCg_HzWdCcGLsm3GYkJgZOpwI7U"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 Добро пожаловать в «Библия 15 минут в день»!\n\n"
        "Читайте Библию всего 15 минут в день."
    )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()