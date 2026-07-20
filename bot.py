import os
import google.generativeai as genai
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")




genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 မင်္ဂလာပါ!\n\nစာပို့လိုက်ရုံနဲ့ AI က TikTok script နဲ့ prompt ရေးပေးပါမယ်။"
    )

async def ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    response = model.generate_content(
        f"""
ရေးပေးပါ။
အကြောင်းအရာ - {user_text}

ထုတ်ပေးရန်
1. TikTok Script (မြန်မာ)
2. Voiceover
3. English Image Prompt
4. TikTok Caption
5. Hashtags ၅ ခု
"""
    )

    await update.message.reply_text(response.text)

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ai_reply))

app.run_polling()
