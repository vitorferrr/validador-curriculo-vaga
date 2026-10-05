import numpy as np

def cosseno(v1: list[float], v2: list[float]) -> float:
    """Calcula a similaridade de cosseno entre dois vetores de embedding.

    Args:
        v1: Primeiro vetor de embedding;
        v2: Segundo vetor de embedding.

    Returns:
        Valor entre -1 e 1 (quanto mais perto de 1, mais parecido o significado..
    """
    v1, v2 = np.array(v1), np.array(v2)
    norma = np.linalg.norm(v1) * np.linalg.norm(v2)
    if norma == 0:
        return 0.0
    return float(np.dot(v1, v2) / norma)
