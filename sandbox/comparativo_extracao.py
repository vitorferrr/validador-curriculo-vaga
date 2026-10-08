"""Compares the 3 resume text extraction methods: direct text,
classic OCR and multimodal vision.
"""
import os
import time
from dotenv import load_dotenv
from google import genai
from infrastructure.ocr.leitor_pdf import LeitorDeCurriculoPDF
from infrastructure.ocr.leitor_ocr import LeitorDeCurriculoOCR
from infrastructure.llm.leitor_curriculo_visao import LeitorDeCurriculoVisao

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

metodos = {
    "texto_direto": LeitorDeCurriculoPDF(),
    "ocr_classico": LeitorDeCurriculoOCR(),
    "multimodal": LeitorDeCurriculoVisao(client),
}

for nome, leitor in metodos.items():
    inicio = time.time()
    texto = leitor.ler("curriculo_teste.pdf")
    duracao = time.time() - inicio
    print(f"[{nome}] {duracao:.2f}s - {len(texto)} caracteres extraídos")
    print(texto[:400])
    print("----------------")