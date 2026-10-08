"""Exploratory sandbox: learn the Qdrant API before integrating it into the project.

Creates a test collection, inserts a few fictional opinions (pareceres) with real
Gemini embeddings and searches for the ones most similar to a new case.
"""
import os

from dotenv import load_dotenv
from google import genai
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

load_dotenv()
client_gemini = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

client_qdrant = QdrantClient(url="http://localhost:6333")

NOME_COLLECTION = "teste_pareceres"

PARECERES_HISTORICOS = [
    "Decisão: APTO. Python, FastAPI, PostgreSQL, 3 anos de experiência.",
    "Decisão: NÃO APTO. Sem experiência com APIs REST nem banco relacional.",
    "Decisão: APTO. Python, Flask, PostgreSQL em produção, sem testes automatizados.",
    "Decisão: NÃO APTO. Experiência apenas com front-end e JavaScript.",
    "Decisão: APTO. Python, Django, PostgreSQL, 5 anos de experiência, com testes.",
]

CASO_NOVO = "Candidato com 2 anos de Python, APIs REST e PostgreSQL."


def gerar_embeddings(textos: list[str]) -> list[list[float]]:
    """Generates one embedding per text, in the same order as the input list."""
    resultado = client_gemini.models.embed_content(
        model="gemini-embedding-001", contents=textos
    )
    return [e.values for e in resultado.embeddings]


def main() -> None:
    embeddings = gerar_embeddings(PARECERES_HISTORICOS + [CASO_NOVO])
    embeddings_historico = embeddings[:-1]
    embedding_caso_novo = embeddings[-1]

    client_qdrant.recreate_collection(
        collection_name=NOME_COLLECTION,
        vectors_config=VectorParams(
            size=len(embeddings_historico[0]),
            distance=Distance.COSINE,
        ),
    )

    points = [
        PointStruct(id=i, vector=emb, payload={"texto": texto})
        for i, (texto, emb) in enumerate(zip(PARECERES_HISTORICOS, embeddings_historico))
    ]

    client_qdrant.upsert(collection_name=NOME_COLLECTION, points=points)

    resultado = client_qdrant.query_points(
        collection_name=NOME_COLLECTION,
        query=embedding_caso_novo,
        limit=2,
    )

    print("Pareceres mais parecidos com o caso novo:")
    for ponto in resultado.points:
        print(f"- (score={ponto.score:.3f}) {ponto.payload['texto']}")


if __name__ == "__main__":
    main()
