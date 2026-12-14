import os
from dotenv import load_dotenv
from google import genai
from config import MODEL_NAME

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ask_gemini(prompt, system=None):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={"system_instruction": system},
    )
    return response.text