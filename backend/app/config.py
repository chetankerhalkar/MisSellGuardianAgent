import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

def get_llm():
    if not OPENAI_API_KEY:
        print("Warning: OPENAI_API_KEY not set.")
    return ChatOpenAI(model=OPENAI_MODEL, api_key=OPENAI_API_KEY)
