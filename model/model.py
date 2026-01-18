from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
load_dotenv()

gemini_api_key = os.getenv("GOOGLE_API_KEY")

model=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=gemini_api_key,
    temperature=0.1,
    max_tokens=1000,
    timeout=30
    )
