class Curriculo:
    """Entidade referente ao currículo do candidato que vai se inscreveu nada vaga
    
    Atributtes:
        id: identificador do currículo;
        texto: Conteúdo de texto que foi extraído do currículo."""

    def __init__(self, id: str, texto: str):
        if not texto.strip():
            raise ValueError("O curriculo não pode ter o texto vazio.")
        self.id = id
        self.texto= texto