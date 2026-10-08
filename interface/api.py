import os
import tempfile

from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from pydantic import BaseModel

from application.use_cases.analisar_compatibilidade import AnalisarCompatibilidade
from infrastructure.llm.extrator_llm import ExtratorDeRequisitosLLM
from infrastructure.ocr.leitor_com_fallback import LeitorDeCurriculoFallback
from infrastructure.ocr.leitor_ocr import LeitorDeCurriculoOCR
from infrastructure.ocr.leitor_pdf import LeitorDeCurriculoPDF

load_dotenv()

app = FastAPI(title="Validador de Currículo x Vaga")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

_client_gemini = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
_leitor = LeitorDeCurriculoFallback(LeitorDeCurriculoPDF(), LeitorDeCurriculoOCR())
_extrator = ExtratorDeRequisitosLLM(_client_gemini)
_caso_de_uso = AnalisarCompatibilidade(_leitor, _extrator)

class RespostaAnalise(BaseModel):
    curriculo: str
    requisitos: dict

@app.post("/analisar", response_model=RespostaAnalise)
async def analisar(curriculo: UploadFile, vaga: str) -> dict:
    conteudo = await curriculo.read()

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as arquivo_temp:
        arquivo_temp.write(conteudo)
        caminho_temp = arquivo_temp.name

    try:
        resultado = _caso_de_uso.executar(caminho_temp, vaga)
    finally:
        os.remove(caminho_temp)

    return resultado
