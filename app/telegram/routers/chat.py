from aiogram import Router, types
from aiogram.filters import CommandStart
from typing import TYPE_CHECKING
from app.container import Container

if TYPE_CHECKING:
    from app.services.llm_service import LLMService

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    welcome_text = (
        "Здравствуйте! Я ваш ИИ-автоюрист.\n\n"
        "Задайте мне любой вопрос по ПДД или штрафам в Республике Узбекистан, "
        "и я постараюсь вам помочь с юридической точки зрения."
    )
    await message.answer(welcome_text)

@router.message()
async def process_user_message(message: types.Message, container: Container):
    if not message.text:
        return
    
    # Send a thinking indicator (e.g., typing action)
    await message.bot.send_chat_action(chat_id=message.chat.id, action="typing")

    try:
        llm_service: "LLMService" = container.get("llm_service")
        
        # In a real scenario, you could pass the user_id to maintain session history.
        # For now, we process as single messages.
        answer = await llm_service.get_legal_advice(message.text)
        
        await message.answer(answer)
    except Exception as e:
        await message.answer("Извините, сейчас я не могу обработать ваш запрос. Попробуйте позже.")
