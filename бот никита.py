import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
import logging

logging.basicConfig(level=logging.INFO)

# ------------------- Настройки -------------------
BOT_TOKEN = "8505130587:AAEjX6wItCda_2MZ26rmsbg-o2DC1hSIKEg"
CHANNEL_ID = "@test123456095645"  # или -100xxxxxxxxxx
AUTOPOST_HOURS = 1  # интервал автопоста в часах
# -------------------------------------------------

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

SERVER_TEXT = """
🔥 **MWarfaceRemake**

🎮 Версия: **1.20.1**
⚙ Forge: **47.4.10**

🧩 **Моды:**
Create, Curios API, CustomNPCs, Geckolib, Plasmo Voice,
Immersive Engineering, Immersive Vehicles,
WorldEdit, Emojiful, Clumps,
TL Skin and Cape и другие

🎨 **Ресурс-паки:**
Low on Fire, Unique Dark, Dramatic Skys,
Connected Glasses, Fast Better Grass

🌍 **IP:** `89.248.236.147:27182`
"""

keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="📋 Скопировать IP",
                callback_data="copy_ip"
            )
        ]
    ]
)

# ------------------- Команда /server -------------------
@dp.message(Command("server"))
async def send_server_info(message: Message):
    await bot.send_message(
        chat_id=CHANNEL_ID,
        text=SERVER_TEXT,
        reply_markup=keyboard,
        parse_mode="Markdown"
    )
    await message.answer("✅ Информация о сервере опубликована в канале")

# ------------------- Кнопка "Скопировать IP" -------------------
@dp.callback_query(lambda c: c.data == "copy_ip")
async def copy_ip(callback):
    await callback.answer(
        "IP: 89.248.236.147:27182",
        show_alert=True
    )

# ------------------- Автопостинг -------------------
async def autopost():
    await asyncio.sleep(10)  # небольшая задержка перед первым постом
    while True:
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=SERVER_TEXT,
            reply_markup=keyboard,
            parse_mode="Markdown"
        )
        logging.info("Автопостинг выполнен")
        await asyncio.sleep(AUTOPOST_HOURS * 3600)

# ------------------- Главная функция -------------------
async def main():
    asyncio.create_task(autopost())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
