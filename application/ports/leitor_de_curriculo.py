from abc import ABC, abstractmethod

class LeitorDeCurriculo(ABC):
    """Contrato de leitura do curriculo"""

    @abstractmethod
    def ler(self, caminho_pdf: str) -> str:
        """Lê o texto de um currículo.

        Args:
            caminho_pdf: Caminho do arquivo de currículo.

        Returns:
            O texto extraído do currículo."""
        
        ...