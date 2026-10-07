from application.ports.parecer_repository import ParecerRepository
from domain.entities.parecer_de_triagem import ParecerDeTriagem

class HomologarParecer:
    """Use case that records a recruiter's decision on a screening assessment.

    This is the human-in-the-loop step: the AI suggestion stays "pendente"
    until a recruiter approves or rejects it, and the result is persisted.

    Attributes:
        repository: Repository used to persist the assessment after the decision.
    """
    def __init__(self, repository: ParecerRepository):
        self._repository = repository

    def executar(self, parecer: ParecerDeTriagem, decisao: str, recrutador: str) -> ParecerDeTriagem:
        """Applies the recruiter's decision to the assessment and saves it.

        Args:
            parecer: Assessment to be decided on.
            decisao: "homologado" or "rejeitado".
            recrutador: Identifier of the recruiter who made the decision.

        Returns:
            The updated assessment.

        Raises:
            ValueError: If the assessment is no longer "pendente", or if the decision is invalid.
        """
        parecer.homologar(decisao, recrutador)
        self._repository.salvar(parecer)
        return parecer