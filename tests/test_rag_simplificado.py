from infrastructure.llm.rag_simplificado import recuperar_pareceres_similares, montar_prompt_com_contexto
import pytest

def test_recuperar_pareceres_similares_ordena_pelo_mais_proximo():
    pareceres = [
        {"texto": "caso A", "embedding": [1, 0]},
        {"texto": "caso B", "embedding": [0, 1]},
        {"texto": "caso C", "embedding": [0.9, 0.1]},
    ]
    resultado = recuperar_pareceres_similares([1, 0], pareceres, top_k=2)
    assert [p["texto"] for p in resultado] == ["caso A", "caso C"]

def test_recuperar_pareceres_similares_com_embedding_zerado():
    pareceres = [
        {"texto": "zerado", "embedding": [0, 0]},
        {"texto": "caso A", "embedding": [1, 0]},
    ]
    with pytest.raises(ValueError):
        recuperar_pareceres_similares([0, 0], pareceres, top_k=2)
    
    resultado = recuperar_pareceres_similares([1, 0], pareceres, top_k=2)
    assert [p["texto"] for p in resultado] == ["caso A", "zerado"]

def test_montar_prompt_com_contexto():
    pareceres = [{"texto": "parecer anterior"}]
    prompt = montar_prompt_com_contexto("caso novo", pareceres)
    assert "parecer anterior" in prompt
    assert "caso novo" in prompt