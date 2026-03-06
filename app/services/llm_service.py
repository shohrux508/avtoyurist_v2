import logging
import google.generativeai as genai
from app.config import settings

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self):
        genai.configure(api_key=settings.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel(
            'gemini-2.5-flash',
            system_instruction="Ты — автоюрист. Твоя задача — отвечать на вопросы пользователей, связанные с Правилами дорожного движения (ПДД) Республики Узбекистан, штрафами и законами. Отвечай вежливо, профессионально, понятно и ссылайся на статьи КоАО и ПДД РУз."
        )
        logger.info("LLM Service initialized.")

    async def get_legal_advice(self, current_query: str) -> str:
        try:
            # You can also add Pinecone retrieval here in the future
            response = self.model.generate_content(current_query)
            return response.text
        except Exception as e:
            logger.error(f"Error calling LLM: {e}")
            return "Произошла ошибка при обращении к базе знаний. Пожалуйста, попробуйте позже."
