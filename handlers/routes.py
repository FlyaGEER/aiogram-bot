from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Bot
import asyncio

router = Router()

subscribers = set()

async def notify(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, "Рассылка!")
                except Exception:
                    pass
        await asyncio.sleep(10)  # Отправлять сообщение каждые 10 секунд

@router.message(Command("start"))
async def start_command(message: Message):
    await message.answer(
        "Привет!\n" \
        "Я могу помочь с расылкой!\n" \
        "Команды:\n" \
        "/subscribe - подписаться на рассылку\n" \
        "/unsubscribe - отписаться от рассылки\n" \
        "/subscribers - показать количество подписчиков" \
        )

# Команда для подписки на рассылку    
@router.message(Command("subscribe"))
async def subscribe_command(message: Message):
    user_id = message.from_user.id
    
    subscribers.add(user_id)

    await message.answer("Вы успешно подписались на рассылку!")

# Команда для отписки от рассылки
@router.message(Command("unsubscribe"))
async def unsubscribe_command(message: Message):
    user_id = message.from_user.id
    
    subscribers.discard(user_id)

    await message.answer("Вы успешно отписались от рассылки!")

# Команда для отображения количества подписчиков
@router.message(Command("subscribers"))
async def subscribers_command(message: Message):
    if not subscribers:
        await message.answer("Пока нет подписчиков.")
        return

    text = "Подписчики:\n"
    for uid in subscribers:
        text += f"- {uid}\n"
    await message.answer(text)
