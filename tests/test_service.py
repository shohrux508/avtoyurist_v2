import pytest
from unittest.mock import patch, MagicMock
from app.services.llm_service import LLMService

@pytest.mark.asyncio
async def test_llm_service():
    with patch("app.services.llm_service.genai"):
        service = LLMService()
        
        # Mocking the model's generate_content
        mock_response = MagicMock()
        mock_response.text = "Это тестовый юридический ответ."
        service.model.generate_content = MagicMock(return_value=mock_response)
        
        answer = await service.get_legal_advice("Тестовый вопрос")
        assert answer == "Это тестовый юридический ответ."
        service.model.generate_content.assert_called_once_with("Тестовый вопрос")
