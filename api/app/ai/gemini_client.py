import os

from google import genai
from dotenv import load_dotenv
from google.genai import types

load_dotenv()

gemini_client = genai.Client(api_key=os.getenv("MODEL_API_KEY"),
                      http_options=types.HttpOptions(timeout=30000))
