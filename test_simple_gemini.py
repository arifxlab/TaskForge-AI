from google import genai
from app.core.config import settings

client = genai.Client(api_key=settings.GOOGLE_API_KEY)

print("Testing Gemini...")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Reply with exactly: Hello TaskForge!"
)

print(response.text)