from application.ports.leitor_de_curriculo import LeitorDeCurriculo

class LeitorDeCurriculoFallback(LeitorDeCurriculo):
    """Tenta texto direto primeiro; se vier vazio, cai para OCR.

    Attributes:
        leitor_pdf: Leitor de texto direto;
        leitor_ocr: Leitor via OCR, usado só quando o texto direto falha."""
    
    def __init__(self, leitor_pdf: LeitorDeCurriculo, leitor_ocr: LeitorDeCurriculo):
        self._leitor_pdf = leitor_pdf
        self._leitor_ocr = leitor_ocr

    def ler(self, caminho_pdf: str) -> str:
        texto = self._leitor_pdf.ler(caminho_pdf)
        if len(texto.strip()) < 20:  # texto curto demais
            texto = self._leitor_ocr.ler(caminho_pdf)
        return texto