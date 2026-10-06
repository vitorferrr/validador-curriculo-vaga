from application.ports.parecer_repository import ParecerRepository

class ParecerRepositoryEmMemoria(ParecerRepository):
    def __init__(self):
        self._pareceres = []

    def salvar(self, parecer) -> None:
        self._pareceres.append(parecer)

    def listar_todos(self) -> list:
        return self._pareceres
    