from aiogram import Bot, Dispatcher
from app.config import settings
from app.container import Container
from app.telegram.routers import chat

async def start_telegram(container: Container):
    bot = Bot(token=settings.BOT_TOKEN)
    dp = Dispatcher()

    # Pass the container into the Dispatcher to bypass globals
    dp["container"] = container

    # Include routers
    dp.include_router(chat.router)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
