import sys, os
from dotenv import load_dotenv
from google import genai
from infrastructure.llm.extrator_llm import ExtratorDeRequisitosLLM
from application.use_cases.extrair_requisitos_da_vaga import ExtrairRequisitosDaVaga

if __name__ == "__main__":
    load_dotenv()
    texto_vaga = sys.stdin.read()
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    caso_de_uso = ExtrairRequisitosDaVaga(ExtratorDeRequisitosLLM(client))
    print(caso_de_uso.executar(texto_vaga))