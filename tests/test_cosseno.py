from infrastructure.utils.funcao_cosseno import cosseno

def test_cosseno_vetores_identicos_e_um():
    assert cosseno([1, 0, 0], [1, 0, 0]) == 1.0

def test_cosseno_vetores_ortogonais_e_zero():
    assert cosseno([1, 0], [0, 1]) == 0.0