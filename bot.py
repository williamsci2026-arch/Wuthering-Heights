import telebot
import requests
import os

# قراءة المتغيرات من Render
TELEGRAM_TOKEN = 7974917740:AAGVLJ8OMMfA4m9fExUNipcl-OQmhHRrDJ8
ELEVENLABS_API_KEY = sk_328a2626111167de8a9da0ee8c35f70bc0869aec25fe22db

bot = telebot.TeleBot(TELEGRAM_TOKEN)
VOICE_CLONE_ID = None

headers = {
    xi-api-key ELEVENLABS_API_KEY
}

# ===========================
# 1) استقبال الصوت وتعلم النبرة
# ===========================
@bot.message_handler(content_types=['voice'])
def handle_voice(message)
    global VOICE_CLONE_ID

    try
        # تحميل ملف الصوت
        file_info = bot.get_file(message.voice.file_id)
        voice_data = bot.download_file(file_info.file_path)

        bot.send_message(message.chat.id, ⏳ جاري معالجة الصوت...)

        # إرسال الصوت إلى ElevenLabs لإنشاء صوت مقلّد
        response = requests.post(
            httpsapi.elevenlabs.iov1voicesadd,
            headers=headers,
            files={files (voice.ogg, voice_data)},
            data={name UserClonedVoice}
        )

        if response.ok
            VOICE_CLONE_ID = response.json().get(voice_id)
            bot.send_message(message.chat.id, ✅ تم إنشاء صوتك بنجاح!nاكتب أي نص لأعيده لك بصوتك.)
        else
            bot.send_message(message.chat.id, ❌ لم أتمكن من معالجة الصوت. حاول مرة أخرى.)

    except Exception as e
        bot.send_message(message.chat.id, f⚠ حدث خطأ غير متوقع {e})


# ===========================
# 2) تحويل النص إلى صوت مقلّد
# ===========================
@bot.message_handler(content_types=['text'])
def handle_text(message)
    global VOICE_CLONE_ID

    if VOICE_CLONE_ID is None
        bot.send_message(message.chat.id, 🎤 أرسل لي تسجيلًا صوتيًا أولًا لأتعلم صوتك.)
        return

    try
        text = message.text

        bot.send_message(message.chat.id, 🔊 جاري توليد الصوت...)

        response = requests.post(
            fhttpsapi.elevenlabs.iov1text-to-speech{VOICE_CLONE_ID},
            headers={
                xi-api-key ELEVENLABS_API_KEY,
                Content-Type applicationjson
            },
            json={text text}
        )

        if response.ok
            audio = response.content
            bot.send_voice(message.chat.id, audio)
        else
            bot.send_message(message.chat.id, ❌ حدث خطأ أثناء توليد الصوت. حاول مرة أخرى.)

    except Exception as e
        bot.send_message(message.chat.id, f⚠ خطأ غير متوقع {e})


# تشغيل البوت
bot.polling(none_stop=True)
