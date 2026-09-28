from application.use_cases.extrair_requisitos_da_vaga import ExtrairRequisitosDaVaga

class ExtratorStub:
    def extrair(self, texto_vaga: str) -> dict:
        return {"requisitos" : ["Python", "Django"], "nivel": "pleno"}

def test_executar_delega_para_o_extrator_e_devolve_o_resultado():
    caso_de_uso = ExtrairRequisitosDaVaga(ExtratorStub())

    resultado = caso_de_uso.executar("texto de qualquer vaga")
    assert resultado == {"requisitos" : ["Python", "Django"], "nivel": "pleno"}