from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT")
api_key = os.getenv("API_KEY")

if not endpoint or not deployment_name or not api_key:
    raise ValueError("Set AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_DEPLOYMENT, and API_KEY in .env.")

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=deployment_name,
    input="What is the capital of France?",
)

print(f"answer: {response.output_text}")
