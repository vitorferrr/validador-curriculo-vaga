from application.ports.leitor_de_curriculo import LeitorDeCurriculo
from application.ports.extrator_de_requisitos import ExtratorDeRequisitos

class AnalisarCompatibilidade:
    def __init__(self, leitor: LeitorDeCurriculo, extrator: ExtratorDeRequisitos):
        self._leitor = leitor;
        self._extrator = extrator;

    def executar(self, caminho_curriculo: str, texto_vaga: str) -> dict:
        """Çê o curriculo e extrai os requisitos da vaga
        
        Args:
            caminho_curriculo: Caminho do arquivo do curriculo
            texto_vaga: Texto da descrição da vaga
            
        Returns:
            Dicionário com o texto do curriculo e os rquisitos da vaga extraídos."""

        texto_curriculo = self._leitor.ler(caminho_curriculo)
        requisitos = self._extrator.extrair(texto_vaga)
        return {"curriculo": texto_curriculo, "requisitos": requisitos}