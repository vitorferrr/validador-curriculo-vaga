from application.ports.extrator_de_requisitos import ExtratorDeRequisitos

class ExtrairRequisitosDaVaga:
    """Use case: extracts technical requirements from a job description text."""

    def __init__(self, extrator: ExtratorDeRequisitos):
        self._extrator = extrator;

    def executar (self, texto_vaga: str) -> dict:
        """Runs the extraction by delegating to the injected Port.

        Args:
            texto_vaga: Text of the job description.

        Returns:
            Dictionary with the extracted requirements."""

        return self._extrator.extrair(texto_vaga)