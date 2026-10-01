from pypdf import PdfReader
from application.ports.leitor_de_curriculo import LeitorDeCurriculo

class LeitorDeCurriculoPDF(LeitorDeCurriculo):
    """Vai tentar ler direto do pdf sem passar pela OCR"""
    def ler(self, caminho_pdf: str) -> str:
        reader = PdfReader(caminho_pdf)
        return "\n".join(p.extract_text() or "" for p in reader.pages)