from telegram import ReplyKeyboardMarkup, KeyboardButton, WebAppInfo, Update
from telegram.ext import Updater, CommandHandler, CallbackContext

# ====== CONFIGURE ======
# Paste your Telegram bot token between the quotes below (do NOT share it!)
BOT_TOKEN = "8415918377:AAFRrMzUVNVnkrtBOPQ0FyshEUl-PFw4638"

# Your Netlify WebApp URL (opens inside Telegram)
WEBAPP_URL = "https://splendorous-meringue-d4d9c8.netlify.app/"

# =======================

def start(update: Update, context: CallbackContext):
    user_first = update.effective_user.first_name or "User"
    kb = [[KeyboardButton(text="🎯 Open Mini App", web_app=WebAppInfo(url=WEBAPP_URL))]]
    reply_markup = ReplyKeyboardMarkup(kb, resize_keyboard=True, one_time_keyboard=False)
    update.message.reply_text(f"Hello {user_first}! Tap the button below to open the Mini App.", reply_markup=reply_markup)

def help_cmd(update: Update, context: CallbackContext):
    update.message.reply_text("Send /start to receive the Open Mini App button.")

def main():
    if BOT_TOKEN == "PASTE_YOUR_TOKEN_HERE" or not BOT_TOKEN:
        print("Please open main.py and paste your bot token into BOT_TOKEN variable before running.")
        return
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler('start', start))
    dp.add_handler(CommandHandler('help', help_cmd))
    print('✅ Bot is starting...')
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()