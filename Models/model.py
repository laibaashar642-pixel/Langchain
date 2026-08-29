import os
from pathlib import Path
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model


env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

print(os.getenv("GROQ_API_KEY"))  # temporary test
model=init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq"
)
response=model.invoke("Hello! Explain langchain in one sentence")
print(response.content)