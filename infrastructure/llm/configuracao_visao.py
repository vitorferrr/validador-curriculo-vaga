from dataclasses import dataclass

PROMPT = "Transcreva todo o texto deste currículo, mantendo a estrutura."
MODELO_PADRAO = "gemini-2.5-flash"


@dataclass(frozen=True)
class ConfiguracaoVisao:
    """Multimodal reader settings, injected instead of hardcoded.

    Attributes:
        modelo: Multimodal model ID;
        prompt: Instruction sent along with the pages;
        temperatura: Response randomness (0 = most deterministic);
        timeout_segundos: Maximum time per request; None uses the SDK default;
        tentativas: Total attempts per request, including the first(1 = no retry).
    """
    modelo: str = MODELO_PADRAO
    prompt: str = PROMPT
    temperatura: float = 0.0
    timeout_segundos: float | None = None
    tentativas: int = 1

    def __post_init__(self):
        if not self.modelo.strip():
            raise ValueError("modelo não pode ser vazio")
        if not self.prompt.strip():
            raise ValueError("prompt não pode ser vazio")
        if not 0 <= self.temperatura <= 2:
            raise ValueError("temperatura deve estar entre 0 e 2")
        if self.timeout_segundos is not None and self.timeout_segundos <= 0:
            raise ValueError("timeout_segundos deve ser maior que 0")
        if self.tentativas < 1:
            raise ValueError("tentativas deve ser >= 1")

    def para_config_da_requisicao(self) -> dict:
        """Builds the generate_content config, with only what was configured."""
        config = {"temperature": self.temperatura}
        http_options = {}
        if self.timeout_segundos is not None:
            http_options["timeout"] = int(self.timeout_segundos * 1000)
        if self.tentativas > 1:
            http_options["retry_options"] = {"attempts": self.tentativas}
        if http_options:
            config["http_options"] = http_options
        return config
