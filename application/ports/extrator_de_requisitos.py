from abc import ABC, abstractmethod

class ExtratorDeRequisitos(ABC):

    @abstractmethod
    def extrair(self, texto_vaga: str) -> dict:
        """Extrai requisitos do texto de uma vaga
        
        Args: 
            texto_vaga: Texto da descrição da vaga.
            
        Reurns:
            Dicionário com os requisitos extraídos."""
        ...