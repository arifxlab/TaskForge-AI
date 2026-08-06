from abc import ABC, abstractmethod

from app.ai.schemas import AIResponse


class BaseAIProvider(ABC):

    @abstractmethod
    async def generate(self, prompt: str) -> AIResponse:
        pass