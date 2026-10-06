from infrastructure.utils.funcao_cosseno import cosseno

def recuperar_pareceres_similares(embedding_novo: list[float], pareceres_com_embedding: list[dict], top_k: int = 3) -> list[dict]:
    """Ordena os parecer es históricos pela similaridade com o caso atual.

    Args:
        embedding_novo: Embedding do caso atual.
        pareceres_com_embedding: Lista de dicts com pelo menos as chaves "texto" e "embedding".
        top_k: Quantos pareceres mais similares retornar.

    Returns:
        Os top_k pareceres mais similares, do mais pro menos parecido."""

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
    """Monta um prompt incluindo pareceres históricos como contexto (RAG).

    Args:
        caso_atual: Descrição do caso que precisa de justificativa.
        pareceres_similares: Pareceres históricos relevantes, mais recentes primeiro.

    Returns:
        Prompt pronto para enviar ao LLM, com o contexto embutido."""
    
    contexto = "\n\n".join(p["texto"] for p in pareceres_similares)
    return f"""Use os pareceres anteriores abaixo como referência de estilo e critério.

Pareceres anteriores similares:
{contexto}

Caso atual:
{caso_atual}

Gere a justificativa técnica para o caso atual."""