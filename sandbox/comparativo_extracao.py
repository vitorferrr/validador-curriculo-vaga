"""Compares the 3 resume text extraction methods: direct text,
classic OCR and multimodal vision.

Usage:
    python sandbox/comparativo_extracao.py curriculo.pdf \
        --modelo gemini-2.5-flash --prompt-arquivo prompt.txt --repeticoes 3 \
        --temperatura 0 --timeout 60 --tentativas 3
"""
import argparse
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dotenv import load_dotenv
from google import genai
from infrastructure.ocr.leitor_pdf import LeitorDeCurriculoPDF
from infrastructure.ocr.leitor_ocr import LeitorDeCurriculoOCR
from infrastructure.llm.configuracao_visao import (
    ConfiguracaoVisao,
    MODELO_PADRAO,
    PROMPT,
)
from infrastructure.llm.leitor_curriculo_visao import LeitorDeCurriculoVisao


def ler_argumentos():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", help="caminho do PDF do currículo")
    parser.add_argument("--modelo", default=MODELO_PADRAO,
                        help="modelo multimodal (padrão: %(default)s)")
    parser.add_argument("--prompt", default=None,
                        help="prompt do método multimodal (texto)")
    parser.add_argument("--prompt-arquivo", default=None,
                        help="arquivo de texto com o prompt do método multimodal")
    parser.add_argument("--temperatura", type=float, default=0.0,
                        help="temperatura do modelo, de 0 a 2 (padrão: %(default)s)")
    parser.add_argument("--timeout", type=float, default=None,
                        help="timeout por requisição em segundos (padrão: do SDK)")
    parser.add_argument("--tentativas", type=int, default=1,
                        help="tentativas por requisição, incluindo a primeira "
                             "(padrão: %(default)s, sem retry)")
    parser.add_argument("--repeticoes", type=int, default=1,
                        help="número de repetições por método (padrão: %(default)s)")
    return parser.parse_args()


def validar(args):
    erros = []
    if not os.path.isfile(args.pdf):
        erros.append(f"PDF não encontrado: {args.pdf}")
    if args.prompt_arquivo and not os.path.isfile(args.prompt_arquivo):
        erros.append(f"Arquivo de prompt não encontrado: {args.prompt_arquivo}")
    if args.prompt and args.prompt_arquivo:
        erros.append("Use apenas um entre --prompt e --prompt-arquivo")
    if args.repeticoes < 1:
        erros.append("--repeticoes deve ser >= 1")
    if not os.environ.get("GEMINI_API_KEY"):
        erros.append("GEMINI_API_KEY não definida (.env ou ambiente)")
    if erros:
        sys.exit("\n".join(f"Erro: {e}" for e in erros))


def montar_configuracao(args) -> ConfiguracaoVisao:
    try:
        return ConfiguracaoVisao(
            modelo=args.modelo,
            prompt=resolver_prompt(args),
            temperatura=args.temperatura,
            timeout_segundos=args.timeout,
            tentativas=args.tentativas,
        )
    except ValueError as e:
        sys.exit(f"Erro: {e}")


def resolver_prompt(args) -> str:
    if args.prompt_arquivo:
        with open(args.prompt_arquivo, encoding="utf-8") as f:
            return f.read().strip()
    return args.prompt or PROMPT


def main():
    load_dotenv()
    args = ler_argumentos()
    validar(args)

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    metodos = {
        "texto_direto": LeitorDeCurriculoPDF(),
        "ocr_classico": LeitorDeCurriculoOCR(),
        "multimodal": LeitorDeCurriculoVisao(client, montar_configuracao(args)),
    }

    for nome, leitor in metodos.items():
        for i in range(1, args.repeticoes + 1):
            inicio = time.time()
            texto = leitor.ler(args.pdf)
            duracao = time.time() - inicio
            print(f"[{nome} #{i}/{args.repeticoes}] {duracao:.2f}s - "
                  f"{len(texto)} caracteres extraídos")
            print(texto[:400])
            print("----------------")
            print("")
            print("")


if __name__ == "__main__":
    main()
