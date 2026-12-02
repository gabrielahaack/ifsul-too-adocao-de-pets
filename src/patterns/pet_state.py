"""Padrão State: os estados possíveis de um pet.

Em vez de o Pet guardar o status numa string e encher o código de if/else,
ele guarda um OBJETO de estado e delega as ações para ele. Cada estado sabe
quais transições são permitidas a partir dele:

    Disponível --iniciar_analise--> Em análise --adotar--> Adotado
    Em análise --cancelar---------> Disponível
    Adotado    --devolver---------> Disponível
"""

from abc import ABC, abstractmethod

from src.excecoes import TransicaoInvalidaError
from src.models.enums import StatusPet


class EstadoPet(ABC):
    """Classe base abstrata dos estados.

    Por padrão, toda transição é inválida e lança TransicaoInvalidaError.
    Cada estado concreto sobrescreve somente as transições que ele permite.
    """

    @property
    @abstractmethod
    def nome(self) -> str:
        pass

    def iniciar_analise(self, pet):
        self._transicao_invalida("iniciar a análise de")

    def adotar(self, pet, adotador):
        self._transicao_invalida("adotar")

    def cancelar(self, pet):
        self._transicao_invalida("cancelar a análise de")

    def devolver(self, pet):
        self._transicao_invalida("devolver")

    def _transicao_invalida(self, acao: str):
        raise TransicaoInvalidaError(
            f"Não é possível {acao} um pet com status '{self.nome}'."
        )


class Disponivel(EstadoPet):
    @property
    def nome(self) -> str:
        return StatusPet.DISPONIVEL.value

    def iniciar_analise(self, pet):
        pet._mudar_estado(EmAnalise())


class EmAnalise(EstadoPet):
    @property
    def nome(self) -> str:
        return StatusPet.EM_ANALISE.value

    def adotar(self, pet, adotador):
        if adotador is None:
            raise TransicaoInvalidaError("É preciso informar o adotador para concluir a adoção.")
        pet._mudar_estado(Adotado(), adotador)

    def cancelar(self, pet):
        pet._mudar_estado(Disponivel())


class Adotado(EstadoPet):
    @property
    def nome(self) -> str:
        return StatusPet.ADOTADO.value

    def devolver(self, pet):
        # O pet volta para o abrigo e perde o vínculo com o adotador
        pet._mudar_estado(Disponivel())
