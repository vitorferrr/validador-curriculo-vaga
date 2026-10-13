from infrastructure.utils.funcao_cosseno import cosseno

def recuperar_pareceres_similares(embedding_novo: list[float], pareceres_com_embedding: list[dict], top_k: int = 3) -> list[dict]:
    """Ranks the historical opinions (pareceres) by similarity to the current case.

    Args:
        embedding_novo: Embedding of the current case.
        pareceres_com_embedding: List of dicts with at least the keys "texto" and "embedding".
        top_k: How many of the most similar opinions to return.

    Returns:
        The top_k most similar opinions, from most to least similar."""

    if not any(embedding_novo):
        raise ValueError(
            "O embedding do caso atual está zerado, favor analisar o texto inserido!"
        )
    
    ranqueados = sorted(
        pareceres_com_embedding,
        key=lambda p: cosseno(embedding_novo, p["embedding"]),
        reverse=True,
        #ordem decrescente para ser do maior valor de similaridade para o menor
    )
    return ranqueados[:top_k]


def montar_prompt_com_contexto(caso_atual: str, pareceres_similares: list[dict]) -> str:
    """Builds a prompt that includes historical opinions (pareceres) as context (RAG).

    Args:
        caso_atual: Description of the case that needs a justification.
        pareceres_similares: Relevant historical opinions, most recent first.

    Returns:
        Prompt ready to be sent to the LLM, with the context embedded."""
    
    contexto = "\n\n".join(p["texto"] for p in pareceres_similares)
    return f"""Use os pareceres anteriores abaixo como referência de estilo e critério.

Pareceres anteriores similares:
{contexto}

Caso atual:
{caso_atual}

Gere a justificativa técnica para o caso atual."""