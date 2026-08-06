from google import genai

from app.ai.base import BaseAIProvider
from app.ai.schemas import AIResponse
from app.core.config import settings


class GeminiProvider(BaseAIProvider):
    def __init__(self):
        self.client = genai.Client(api_key=settings.GOOGLE_API_KEY)
        self.model = "gemini-3.5-flash"

    async def generate(self, prompt: str) -> AIResponse:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        return AIResponse(
            text=response.text,
            provider="google",
            model=self.model,
        )