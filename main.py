import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import nltk
from nltk.chat.util import Chat, reflections

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TOKEN:
    raise RuntimeError("TELEGRAM_TOKEN не найден! Проверьте файл .env")

pairs = [
    (r'привет|здра(в)?ствуй',       ['Привет! Как могу помочь?']),
    (r'погода',                     ['Сейчас посмотрю...']),
    (r'спасибо',                    ['Пожалуйста! Обращайтесь.']),
]

chatbot = Chat(pairs, reflections)

async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Напишите что-нибудь.")

async def process_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").lower()
    reply = chatbot.respond(text)
    await update.message.reply_text(reply or "Извините, не понял. Попробуйте задать другой вопрос.")

if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler('start', start_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, process_message))
    app.run_polling()
