from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
from app.config import GROQ_API_KEY, MODEL_NAME

client = Groq(api_key=GROQ_API_KEY)

def extract_entities(text):
    prompt = f"""
    Extract ONLY in this format:

    Symptoms:
    - ...
    Diagnosis:
    - ...
    Treatment:
    - ...

    No numbering.
    No extra text.
    No explanations.

    Report:
    {text}
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content