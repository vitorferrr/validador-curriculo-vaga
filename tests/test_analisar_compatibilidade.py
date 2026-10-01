from application.use_cases.analisar_compatibilidade import AnalisarCompatibilidade

class LeitorStub:
    def ler(self, caminho): return "texto do currículo"

class ExtratorStub:
    def extrair(self, texto_vaga): return {"requisitos": ["Python"]}

def test_executar_combina_leitura_e_extracao():
    caso_de_uso = AnalisarCompatibilidade(LeitorStub(), ExtratorStub())
    resultado = caso_de_uso.executar("curriculo.pdf", "texto da vaga")
    assert resultado["curriculo"] == "texto do currículo"
    assert resultado["requisitos"] == {"requisitos": ["Python"]}