from pypdf import PdfReader
from application.ports.leitor_de_curriculo import LeitorDeCurriculo

class LeitorDeCurriculoPDF(LeitorDeCurriculo):
    """Reads the text directly from the PDF, without going through OCR."""
    def ler(self, caminho_pdf: str) -> str:
        reader = PdfReader(caminho_pdf)
        return "\n".join(p.extract_text() or "" for p in reader.pages)