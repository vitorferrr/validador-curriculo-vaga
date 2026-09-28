from application.ports.extrator_de_requisitos import ExtratorDeRequisitos

class ExtrairRequisitosDaVaga:
    """Caso de uso: extrai requisitos técnicos do texto de uma vaga."""

    def __init__(self, extrator: ExtratorDeRequisitos):
        self._extrator = extrator;

    def executar (self, texto_vaga: str) -> dict:
        """Vai executar a extração delegando ao Port que vai ser injetado
        
        Args:
            texto_vaga: Texto da descrição da vaga.
            
        Returns:
            Dicionário com os requisitos extraidos."""

        return self._extrator.extrair(texto_vaga)