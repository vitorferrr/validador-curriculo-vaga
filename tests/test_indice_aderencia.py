import pytest
from domain.value_objects.indice_aderencia import IndiceAderencia

def test_indice_aceita_valor_valido():
    assert IndiceAderencia(75).valor == 75

def test_indice_rejeita_valor_acima_100():
    with pytest.raises(ValueError): IndiceAderencia(101)

def test_indice_rejeita_valor_abaixo_0():
    with pytest.raises(ValueError): IndiceAderencia(-1)