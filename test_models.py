from google import genai
from app.core.config import settings

client = genai.Client(api_key=settings.GOOGLE_API_KEY)

print("Available Gemini models:\n")

for model in client.models.list():
    print(model.name)