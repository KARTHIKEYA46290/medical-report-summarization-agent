from groq import Groq
from app.utils.prompts import medical_prompt
from dotenv import load_dotenv
import os

load_dotenv()
from app.config import GROQ_API_KEY, MODEL_NAME

client = Groq(api_key=GROQ_API_KEY)

def summarize(text):
    prompt = f"""
    You are a medical assistant.

    Return output STRICTLY in this format:

    Summary: ...
    Key Findings:
    - ...
    Suggested Follow-ups:
    - ...

    Keep it clean and structured.

    DO NOT leave any section empty.

    Report:
    {text}
    """
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content