import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key) if api_key else None


def get_ai_response(question: str, context: str):

    if not client:
        return None

    prompt = f"""
    You are a helpful customer support assistant.

    Answer the customer using ONLY the information below.
    Never invent order details or store policies.
    If information is missing or uncertain, say human support is needed.

    Context:
    {context}

    Customer question:
    {question}
    """

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
     )

    return response.text