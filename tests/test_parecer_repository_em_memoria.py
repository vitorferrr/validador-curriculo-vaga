from infrastructure.repositories.parecer_repository_em_memoria import ParecerRepositoryEmMemoria

def test_salvar_e_listar_todos():
    repo = ParecerRepositoryEmMemoria()
    repo.salvar("parecer-1")
    repo.salvar("parecer-2")
    assert repo.listar_todos() == ["parecer-1", "parecer-2"]