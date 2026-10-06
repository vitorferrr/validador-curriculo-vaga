"""Compara a justificativa gerada com e sem contexto recuperado (RAG).

Gera a justificativa duas vezes para o mesmo caso: uma só com a descrição
do caso e outra com os pareceres históricos mais parecidos no prompt.
"""
import os

from dotenv import load_dotenv
from google import genai

from infrastructure.llm.rag_simplificado import montar_prompt_com_contexto, recuperar_pareceres_similares


PARECERES_HISTORICOS = [
    "Decisão sugerida: APTO (índice 84). Pontos fortes: 3 anos com Python e "
    "FastAPI, PostgreSQL e testes com pytest. Lacunas: pouca experiência com "
    "Docker. Recomendação: homologar e acompanhar a evolução em containers.",
    "Decisão sugerida: NÃO APTO (índice 52). Pontos fortes: boa base em lógica "
    "de programação. Lacunas: nenhuma experiência com APIs REST nem com banco "
    "relacional. Recomendação: rejeitar para a vaga pleno e indicar para júnior.",
    "Decisão sugerida: APTO (índice 78). Pontos fortes: Python, Flask e "
    "PostgreSQL em produção. Lacunas: sem testes automatizados. Recomendação: "
    "homologar com condição de treinamento em TDD.",
    "Decisão sugerida: NÃO APTO (índice 41). Pontos fortes: experiência sólida "
    "em front-end com Angular. Lacunas: perfil sem backend. Recomendação: "
    "rejeitar para esta vaga e reaproveitar em vagas de front-end.",
]

CASO_ATUAL = (
    "Candidato: 2 anos de experiência com Python, Flask, APIs REST e PostgreSQL; "
    "nunca usou Docker; escreve testes unitários com pytest. "
    "Vaga: desenvolvedor backend Python pleno; exige Python, FastAPI, "
    "PostgreSQL, Docker e testes automatizados."
)


def gerar_embeddings(client, textos: list[str]) -> list[list[float]]:
    """Gera um embedding para cada texto, na mesma ordem da lista.

    Args:
        client: Cliente do Gemini (genai.Client).
        textos: Textos que serão transformados em vetores.

    Returns:
        Lista de vetores, um por texto."""
    
    resultado = client.models.embed_content(model="gemini-embedding-001", contents=textos)
    return [e.values for e in resultado.embeddings]


def gerar_texto(client, prompt: str) -> str:
    """Envia um prompt ao Gemini e devolve o texto da resposta.

    Args:
        client: Cliente do Gemini (genai.Client).
        prompt: Prompt completo a ser enviado.

    Returns:
        O texto gerado pelo modelo."""
    
    resposta = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={"temperature": 0},
    )
    return resposta.text


def main() -> None:
    """Roda o comparativo e imprime as duas justificativas."""
    load_dotenv()
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

    embeddings = gerar_embeddings(client, PARECERES_HISTORICOS + [CASO_ATUAL])
    pareceres = [
        {"texto": texto, "embedding": embedding}
        for texto, embedding in zip(PARECERES_HISTORICOS, embeddings[:-1])
    ]
    embedding_caso = embeddings[-1]

    similares = recuperar_pareceres_similares(embedding_caso, pareceres, top_k=2)

    prompt_sem_contexto = (
        f"Caso atual:\n{CASO_ATUAL}\n\nGere a justificativa técnica para o caso atual."
    )
    prompt_com_contexto = montar_prompt_com_contexto(CASO_ATUAL, similares)

    print("=== PARECERES RECUPERADOS ===")
    for p in similares:
        print("-", p["texto"])
    print("\n=== SEM CONTEXTO ===")
    print(gerar_texto(client, prompt_sem_contexto))
    print("\n=== COM CONTEXTO ===")
    print(gerar_texto(client, prompt_com_contexto))


if __name__ == "__main__":
    main()