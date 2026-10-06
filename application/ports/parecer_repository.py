from abc import ABC, abstractmethod

class ParecerRepository(ABC):
    @abstractmethod
    def salvar(self, parecer) -> None:
        """Salva um parecer no repositório.
        
        Args:
            parecer: O parecer a ser salvo.
        """
        pass

    @abstractmethod
    def listar_todos(self) -> list:
        """Lista todos os pareceres no repositório.
        
        Returns:
            Uma lista com todos os pareceres.
        """
        pass