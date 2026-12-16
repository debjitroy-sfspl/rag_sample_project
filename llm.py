
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

# Initialize Gemini client
client = genai.Client(api_key=api_key)


def generate_answer(question, context):
    prompt = f"""
You are an assistant that answers questions using the
provided document context.

Instructions:
1. Answer using only the information in the context.
2. Do not make up facts or use outside knowledge.
3. If the answer is not available in the context,
   clearly say that the provided documents do not contain
   the answer.
4. Give a clear and concise answer.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
