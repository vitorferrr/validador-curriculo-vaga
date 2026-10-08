from pdf2image import convert_from_path
from application.ports.leitor_de_curriculo import LeitorDeCurriculo

PROMPT = "Transcreva todo o texto deste currículo, mantendo a estrutura."


class LeitorDeCurriculoVisao(LeitorDeCurriculo):
    """Adapter that sends the resume directly to the multimodal model.

    Unlike classic OCR, the model "reads" the entire page instead of
    recognizing it character by character.
    """

    def __init__(self, client):
        self._client = client

    def ler(self, caminho_pdf: str) -> str:
        paginas = convert_from_path(caminho_pdf)
        resposta = self._client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[*paginas, PROMPT],
            config={"temperature": 0},
        )
        return resposta.text