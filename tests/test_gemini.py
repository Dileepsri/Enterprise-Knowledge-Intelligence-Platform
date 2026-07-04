import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="Reply with exactly one word: Hello"
    )

    print("SUCCESS")
    print(response.text)

except Exception as e:
    print(type(e).__name__)
    print(e)