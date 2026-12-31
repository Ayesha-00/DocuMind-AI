import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Retrieve API key
api_key = os.getenv("GEMINI_API_KEY")

# Check whether API key exists
if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Send a test prompt
response = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain artificial intelligence in two simple sentences."
)

# Display response
print("Gemini API connection successful!")
print(response.output_text)