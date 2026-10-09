import os
from google.genai import errors
from pdf2image import convert_from_path
from application.ports.leitor_de_curriculo import LeitorDeCurriculo
from infrastructure.llm.configuracao_visao import ConfiguracaoVisao


class LeitorDeCurriculoVisao(LeitorDeCurriculo):
    """Adapter that sends the resume directly to the multimodal model.

    Unlike classic OCR, the model "reads" the entire page instead of
    recognizing it character by character.

    Attributes:
        config: Model, prompt, temperature, timeout and retry settings;
        leitor_reserva: Optional reader used only when the Gemini API fails
            (e.g. OCR). Without it, the API error is propagated.
    """

    def __init__(self, client, config: ConfiguracaoVisao | None = None, leitor_reserva: LeitorDeCurriculo | None = None):
        self._client = client
        self._config = config or ConfiguracaoVisao()
        self._leitor_reserva = leitor_reserva

    def ler(self, caminho_pdf: str) -> str:
        if not os.path.isfile(caminho_pdf):
            raise FileNotFoundError(f"PDF não encontrado: {caminho_pdf}")
        paginas = convert_from_path(caminho_pdf)
        try:
            resposta = self._client.models.generate_content(
                model=self._config.modelo,
                contents=[*paginas, self._config.prompt],
                config=self._config.para_config_da_requisicao(),
            )
        except errors.APIError:
            if self._leitor_reserva is None:
                raise
            return self._leitor_reserva.ler(caminho_pdf)
        return resposta.text
