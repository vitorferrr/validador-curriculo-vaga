class IndiceAderencia:
    """Value Object referente ao indice de aderência no domínio [0-100]
    
    Atributtes:
        valor: O indice de aderência varia entre 0 e 100. """

    def __init__(self, valor: float):
        if not 0 <= valor <= 100:
            raise ValueError("O Indice de aderência deve receber um valor que esteja dentro de um intervalo entre 0 e 100, e recebeu {valor}")
        self._valor = valor

    @property
    def valor(self) -> float:
        return self._valor

    def __eq__(self, other):
        """Vai comparar dois VOs pelo valor (ex: IndiceAderencia(75) == IndiceAderencia(75))"""
        return isinstance(other, IndiceAderencia) and self._valor == other._valor