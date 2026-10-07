import pytest
from domain.entities.parecer_de_triagem import ParecerDeTriagem
from domain.value_objects.indice_aderencia import IndiceAderencia

def test_nao_permite_homologar_duas_vezes():
    parecer = ParecerDeTriagem("1", IndiceAderencia(80), "apto")
    parecer.homologar("homologado", "recrutador-x")
    with pytest.raises(ValueError):
        parecer.homologar("homologado", "recrutador-x")

def test_rejeita_decisao_invalida():
    parecer = ParecerDeTriagem("1", IndiceAderencia(80), "apto")
    with pytest.raises(ValueError):
        parecer.homologar("aprovado", "recrutador-x")