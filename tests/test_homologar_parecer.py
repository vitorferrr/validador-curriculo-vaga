from application.use_cases.homologar_parecer import HomologarParecer
from domain.entities.parecer_de_triagem import ParecerDeTriagem
from domain.value_objects.indice_aderencia import IndiceAderencia

class RepositorioMock:
    def __init__(self):
        self.salvos = []
    def salvar(self, parecer):
        self.salvos.append(parecer)
    def listar_todos(self):
        return list(self.salvos)

def test_executar_homologacao():
    parecer = ParecerDeTriagem("1", IndiceAderencia(80), "apto")
    caso_de_uso = HomologarParecer(RepositorioMock())
    resultado = caso_de_uso.executar(parecer, "homologado", "recrutador-x")
    assert resultado.status == "homologado"