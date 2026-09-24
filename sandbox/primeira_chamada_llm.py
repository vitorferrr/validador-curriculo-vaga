import os
from google import genai

from dotenv import load_dotenv
load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

response = client.models.generate_content(
    model="gemini-2.5-flash", 
    contents="Liste 3 requisitos técnicos comuns numa vaga de backend Python.",
)

print(response.text)
print("---")
print("Metadados de uso (tokens):", response.usage_metadata)