import pytesseract
from pdf2image import convert_from_path
from application.ports.leitor_de_curriculo import LeitorDeCurriculo

class LeitorDeCurriculoOCR(LeitorDeCurriculo):
    """Adapter that reads a scanned PDF using Tesseract."""
    def ler(self, caminho_pdf: str) -> str:
        paginas = convert_from_path(caminho_pdf)
        return "\n".join(pytesseract.image_to_string(p) for p in paginas)
