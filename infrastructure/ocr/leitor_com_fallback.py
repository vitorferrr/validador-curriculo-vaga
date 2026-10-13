from application.ports.leitor_de_curriculo import LeitorDeCurriculo

class LeitorDeCurriculoFallback(LeitorDeCurriculo):
    """Tries direct text extraction first; if the result is empty, falls back to OCR.

    Attributes:
        leitor_pdf: Direct text reader.
        leitor_ocr: OCR-based reader, used only when direct text extraction fails."""
    
    def __init__(self, leitor_pdf: LeitorDeCurriculo, leitor_ocr: LeitorDeCurriculo):
        self._leitor_pdf = leitor_pdf
        self._leitor_ocr = leitor_ocr

    def ler(self, caminho_pdf: str) -> str:
        texto = self._leitor_pdf.ler(caminho_pdf)
        if len(texto.strip()) < 20:  # texto curto demais
            texto = self._leitor_ocr.ler(caminho_pdf)
        return texto