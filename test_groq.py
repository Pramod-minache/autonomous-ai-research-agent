
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

# Connect to Groq
client = Groq(api_key=api_key)

# Send a test message
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Explain what an AI agent is in simple English."
        }
    ]
)

# Display AI response
print("\nAI CONNECTION SUCCESSFUL!")
print(response.choices[0].message.content)
