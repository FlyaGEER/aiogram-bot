from os import getenv
import asyncio
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from handlers.routes import router, notify

load_dotenv()
TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher()
dp.include_router(router)


async def main():
    bot = Bot(token=TOKEN)

    asyncio.create_task(notify(bot))

    print("Bot is starting...")
    await dp.start_polling(bot)

# Для запуска бота напиши "python main.py" в терминале
if __name__ == "__main__":
    asyncio.run(main())