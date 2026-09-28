import json
from google import genai
from application.ports.extrator_de_requisitos import ExtratorDeRequisitos

class ExtratorDeRequisitosLLM(ExtratorDeRequisitos):
    """É o adapter que vai extrair requisitos via LLM (no meu caso eu to usando o Gemini)."""

    def __init__(self, client):
        self._client = client

    def extrair(self, texto_vaga: str) -> dict:
        prompt = f"""Extraia os requisitos técnicos da vaga abaixo em JSON estrito,
                no formato {{"requisitos": ["..."], "nivel": "..."}}. Responda SOMENTE o JSON.

                Vaga: {texto_vaga}"""
        
        resposta = self._client.models.generate_content(
            model="gemini-2.5-flash",
            contents = prompt,
            config={"response_mime_type": "application/json", "temperature": 0},
        )

        return json.loads(resposta.text)