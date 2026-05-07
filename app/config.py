import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.1-8b-instant"
API_URL = "http://127.0.0.1:8000/summarize"

# # ------------------ MODEL CONFIG ------------------
# MODEL_NAME = "llama-3.1-8b-instant"

# # ------------------ API CONFIG ------------------
# API_URL = "http://127.0.0.1:8000/summarize"

# # ------------------ APP SETTINGS ------------------
# APP_NAME = "Medical Report Summarizer"