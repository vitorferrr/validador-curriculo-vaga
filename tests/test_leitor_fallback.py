from infrastructure.ocr.leitor_com_fallback import LeitorDeCurriculoFallback

class LeitorVazioStub:
    """Vai simular quando não encontrar o texto"""
    def ler(self, caminho_pdf: str) -> str:
        return ""

class LeitorComTextoStub:
    """Vai simulhar quando encontrar o texto"""
    def ler(self, caminho_pdf: str) -> str:
        return "O texto foi encontrado com sucesso!"

def test_usa_texto_direto_quando_disponivel():
    leitor = LeitorDeCurriculoFallback(LeitorComTextoStub(), LeitorVazioStub())
    assert leitor.ler("qualquer.pdf") == "texto extraído com sucesso"

def test_cai_para_ocr_quando_texto_direto_vem_vazio():
    leitor = LeitorDeCurriculoFallback(LeitorVazioStub(), LeitorComTextoStub())
    assert leitor.ler("qualquer.pdf") == "texto extraído com sucesso"