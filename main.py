import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Get the bot token from environment variables
BOT_TOKEN = '7395511462:AAGxeTvK8yikfPar5hkZr3NLSrhfKzRWpXk'

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set.")

# Initialize bot and dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def handle_start(message: types.Message):
    """
    This handler receives messages with `/start` command
    """
    await message.answer(f"Hello, {message.from_user.full_name}! I'm a simple Aiogram bot.")

async def main():
    """
    Starts the bot and keeps it running
    """
    print("Bot started polling...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
