import pytest
from google.genai import errors
from infrastructure.llm import leitor_curriculo_visao
from infrastructure.llm.configuracao_visao import ConfiguracaoVisao
from infrastructure.llm.leitor_curriculo_visao import LeitorDeCurriculoVisao


PAGINA_1 = object()
PAGINA_2 = object()


class RespostaStub:
    text = "texto transcrito"


class ModelsMock:
    def __init__(self):
        self.chamadas = []

    def generate_content(self, **kwargs):
        self.chamadas.append(kwargs)
        return RespostaStub()


class ModelsComErroDeApiStub:
    def generate_content(self, **kwargs):
        raise errors.APIError(503, {"error": {"message": "indisponível"}})


class ClientMock:
    def __init__(self):
        self.models = ModelsMock()


class ClientStub:
    def __init__(self, models):
        self.models = models


class LeitorReservaMock:
    def __init__(self):
        self.caminhos = []

    def ler(self, caminho_pdf: str) -> str:
        self.caminhos.append(caminho_pdf)
        return "texto do leitor de reserva"


def _pdf_falso(tmp_path, monkeypatch):
    pdf = tmp_path / "curriculo.pdf"
    pdf.write_bytes(b"")
    monkeypatch.setattr(
        leitor_curriculo_visao,
        "convert_from_path",
        lambda caminho: [PAGINA_1, PAGINA_2],
    )
    return str(pdf)


def test_contents_tem_paginas_seguidas_do_prompt(tmp_path, monkeypatch):
    caminho = _pdf_falso(tmp_path, monkeypatch)
    client = ClientMock()
    leitor = LeitorDeCurriculoVisao(client, ConfiguracaoVisao(prompt="meu prompt"))

    leitor.ler(caminho)

    assert client.models.chamadas[0]["contents"] == [PAGINA_1, PAGINA_2, "meu prompt"]


def test_usa_leitor_de_reserva_quando_api_falha(tmp_path, monkeypatch):
    caminho = _pdf_falso(tmp_path, monkeypatch)
    reserva = LeitorReservaMock()
    leitor = LeitorDeCurriculoVisao(
        ClientStub(ModelsComErroDeApiStub()), leitor_reserva=reserva
    )

    assert leitor.ler(caminho) == "texto do leitor de reserva"
    assert reserva.caminhos == [caminho]


def test_pdf_inexistente_levanta_erro_sem_chamar_a_api(tmp_path):
    client = ClientMock()
    reserva = LeitorReservaMock()
    leitor = LeitorDeCurriculoVisao(client, leitor_reserva=reserva)
    caminho = str(tmp_path / "nao_existe.pdf")

    with pytest.raises(FileNotFoundError, match="nao_existe.pdf"):
        leitor.ler(caminho)

    assert client.models.chamadas == []
    assert reserva.caminhos == []
