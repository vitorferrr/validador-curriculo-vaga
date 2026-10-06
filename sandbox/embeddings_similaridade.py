import numpy as np

import os
from dotenv import load_dotenv
from google import genai

from infrastructure.utils.funcao_cosseno import cosseno

load_dotenv()

def comparar_textos_exemplo() -> None:
    """Faz a comparação de dois textos de exemplo usando so embeddings reais do Gemini.
    
    Vai imprimir a similaridade de cosseno entre um curriculo e uma vaga exemplo"""
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

    textos = [
        "Desenvolvedor backend Python com 2 anos de experiência em Angular e APIs REST.",
        "Vaga para backend Python, conhecimento em Angular e MySQL, entrada semana que vem."
    ]
    resultado = client.models.embed_content(model="gemini-embedding-001", contents=textos)
    emb_curriculo, emb_vaga = [e.values for e in resultado.embeddings]

    print("Similaridade:", cosseno(emb_curriculo, emb_vaga))

if __name__ == "__main__":
    comparar_textos_exemplo()