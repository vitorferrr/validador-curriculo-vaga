from application.ports.leitor_de_curriculo import LeitorDeCurriculo
from application.ports.extrator_de_requisitos import ExtratorDeRequisitos

class AnalisarCompatibilidade:
    def __init__(self, leitor: LeitorDeCurriculo, extrator: ExtratorDeRequisitos):
        self._leitor = leitor;
        self._extrator = extrator;

    def executar(self, caminho_curriculo: str, texto_vaga: str) -> dict:
        """Reads the resume and extracts the job requirements.

        Args:
            caminho_curriculo: Path to the resume file.
            texto_vaga: Text of the job description.

        Returns:
            Dictionary with the resume text and the extracted job requirements."""

        texto_curriculo = self._leitor.ler(caminho_curriculo)
        requisitos = self._extrator.extrair(texto_vaga)
        return {"curriculo": texto_curriculo, "requisitos": requisitos}