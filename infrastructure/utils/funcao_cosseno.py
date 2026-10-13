import numpy as np

def cosseno(v1: list[float], v2: list[float]) -> float:
    """Computes the cosine similarity between two embedding vectors.

    Args:
        v1: First embedding vector.
        v2: Second embedding vector.

    Returns:
        Value between -1 and 1 (the closer to 1, the more similar the meaning).
    """
    v1, v2 = np.array(v1), np.array(v2)
    norma = np.linalg.norm(v1) * np.linalg.norm(v2)
    if norma == 0:
        return 0.0
    return float(np.dot(v1, v2) / norma)
