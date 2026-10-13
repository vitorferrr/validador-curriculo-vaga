class Curriculo:
    """Entity representing the resume of a candidate who applied for a job.

    Attributes:
        id: Resume identifier.
        texto: Text content extracted from the resume."""

    def __init__(self, id: str, texto: str):
        if not texto.strip():
            raise ValueError("O curriculo não pode ter o texto vazio.")
        self.id = id
        self.texto= texto