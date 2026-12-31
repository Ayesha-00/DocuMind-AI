
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(
            attempts=1
        ),
        timeout=60000
    )
)

print("Testing Gemini with retries disabled...")

start = time.perf_counter()

try:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Reply with only the word OK."
    )

    print("Response:", response.text)

except Exception as error:
    print("API Error:", repr(error))

finally:
    elapsed = time.perf_counter() - start
    print(f"Elapsed Time: {elapsed:.2f} seconds")
