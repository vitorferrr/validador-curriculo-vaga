class IndiceAderencia:
    """Value Object representing the adherence index, in the domain [0-100].

    Attributes:
        valor: The adherence index, ranging from 0 to 100."""

    def __init__(self, valor: float):
        if not 0 <= valor <= 100:
            raise ValueError("O Indice de aderência deve receber um valor que esteja dentro de um intervalo entre 0 e 100, e recebeu {valor}")
        self._valor = valor

    @property
    def valor(self) -> float:
        return self._valor

    def __eq__(self, other):
        """Compares two VOs by value (e.g. IndiceAderencia(75) == IndiceAderencia(75))."""
        return isinstance(other, IndiceAderencia) and self._valor == other._valor