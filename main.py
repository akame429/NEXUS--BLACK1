import os
import threading
import logging
from flask import Flask, jsonify, request, send_from_directory
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from config import BOT_TOKEN, WEBAPP_URL
from database import init_db, save_user, get_user
from security import validate_init_data

logging.basicConfig(level=logging.INFO)
app = Flask(__name__, static_folder="web")
bot = None

@app.get("/")
def index():
    return send_from_directory("web", "index.html")

@app.get("/<path:path>")
def static_files(path):
    return send_from_directory("web", path)

@app.get("/api/health")
def health():
    return jsonify({"ok": True, "service": "NEXUS//BLACK"})

def authorized_user():
    init_data = request.headers.get("X-Telegram-Init-Data", "")
    user = validate_init_data(init_data, BOT_TOKEN)
    return user

@app.post("/api/auth")
def api_auth():
    if not BOT_TOKEN:
        return jsonify({"ok": False, "error": "BOT_TOKEN is not configured"}), 503
    user = authorized_user()
    if not user:
        return jsonify({"ok": False, "error": "Открой приложение через Telegram"}), 401
    save_user(user)
    return jsonify({"ok": True, "user": get_user(user["id"])})

@app.get("/api/me")
def api_me():
    if not BOT_TOKEN:
        return jsonify({"ok": False, "error": "BOT_TOKEN is not configured"}), 503
    user = authorized_user()
    if not user:
        return jsonify({"ok": False, "error": "Telegram authorization required"}), 401
    save_user(user)
    return jsonify({"ok": True, "user": get_user(user["id"])})

def start_bot():
    global bot
    if not BOT_TOKEN:
        logging.error("BOT_TOKEN is missing. Add it in Render Environment.")
        return
    bot = telebot.TeleBot(BOT_TOKEN)

    @bot.message_handler(commands=["start"])
    def start(message):
        keyboard = InlineKeyboardMarkup()
        keyboard.add(InlineKeyboardButton("Открыть NEXUS//BLACK", web_app=WebAppInfo(url=WEBAPP_URL)))
        bot.send_message(
            message.chat.id,
            "Добро пожаловать в NEXUS//BLACK.\nНажми кнопку ниже, чтобы открыть приложение.",
            reply_markup=keyboard
        )

    @bot.message_handler(commands=["help"])
    def help_command(message):
        bot.send_message(message.chat.id, "Используй /start, чтобы открыть NEXUS//BLACK.")

    logging.info("Telegram bot polling started")
    bot.infinity_polling(skip_pending=True, timeout=30, long_polling_timeout=30)

if __name__ == "__main__":
    init_db()
    threading.Thread(target=start_bot, daemon=True, name="telegram-bot").start()
    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port, threaded=True)
