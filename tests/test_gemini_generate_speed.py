
import os
import time

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found.")

client = genai.Client(api_key=api_key)

print("Testing Gemini generateContent API...")

start_time = time.perf_counter()

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Reply with only the word OK."
)

end_time = time.perf_counter()

print("\nGemini Response:", response.text)
print(
    f"API Response Time: {end_time - start_time:.2f} seconds"
)
