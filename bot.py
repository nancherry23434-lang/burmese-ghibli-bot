import os
from openai import OpenAI
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
HF_TOKEN = os.getenv("HF_TOKEN")

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=HF_TOKEN,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 မင်္ဂလာပါ!\n\n"
        "စာတစ်ကြောင်းပို့လိုက်ရုံနဲ့\n\n"
        "💡 Idea\n"
        "🎬 TikTok Script\n"
        "🎙 Voiceover\n"
        "🖼 Image Prompt\n"
        "🎥 Video Prompt\n"
        "📝 Caption\n"
        "#️⃣ Hashtags\n\n"
        "အကုန်ထုတ်ပေးပါမယ်။"
    )

async def ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    prompt = f"""
You are a professional TikTok content creator.

Topic:
{user_text}

Return ONLY in this format:

💡 Viral Idea

🎬 TikTok Script

🎙 Voiceover (Myanmar)

🖼 English Image Prompt

🎥 English Video Prompt

📝 TikTok Caption

#️⃣ 5 Viral Hashtags
"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b:fastest",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=1200,
        )

        answer = response.choices[0].message.content

        await update.message.reply_text(answer)

    except Exception as e:
        await update.message.reply_text(f"❌ Error:\n{e}")

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ai_reply))

print("✅ Bot Started...")
app.run_polling()
