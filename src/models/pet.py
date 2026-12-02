from abc import ABC, abstractmethod

from src.excecoes import DadoInvalidoError
from src.models.enums import Genero, StatusPet
from src.patterns.pet_state import Disponivel


class Pet(ABC):
    """Representa um pet qualquer do abrigo.

    Abstração: Pet é uma classe abstrata (ABC). Ela define o que todo pet
    tem e sabe fazer, mas não pode ser instanciada direto: só as espécies
    concretas (Cachorro, Gato, Passaro), que implementam os métodos abstratos.
    """

    def __init__(self, nome: str, raca: str, genero: Genero, idade: int):
        # Encapsulamento: os atributos ficam "protegidos" (prefixo _) e são
        # acessados por @property. Os setters validam os valores.
        self._id = None
        self.nome = nome
        self.raca = raca
        self.genero = genero
        self.idade = idade
        # State: todo pet começa no estado Disponível
        self._estado = Disponivel()
        self._adotador = None

    # ---------- propriedades ----------

    @property
    def id(self):
        return self._id

    def definir_id(self, novo_id: int):
        # O id é gerado pelo PetRegistry no cadastro e não pode mudar depois
        if self._id is not None:
            raise DadoInvalidoError("O id deste pet já foi definido.")
        self._id = novo_id

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str):
        if not isinstance(valor, str) or valor.strip() == "":
            raise DadoInvalidoError("O nome do pet não pode ficar vazio.")
        self._nome = valor.strip()

    @property
    def raca(self) -> str:
        return self._raca

    @raca.setter
    def raca(self, valor: str):
        if not isinstance(valor, str) or valor.strip() == "":
            raise DadoInvalidoError("A raça do pet não pode ficar vazia.")
        self._raca = valor.strip()

    @property
    def genero(self) -> Genero:
        return self._genero

    @genero.setter
    def genero(self, valor: Genero):
        if not isinstance(valor, Genero):
            raise DadoInvalidoError("Gênero inválido. Use Macho ou Fêmea.")
        self._genero = valor

    @property
    def idade(self) -> int:
        return self._idade

    @idade.setter
    def idade(self, valor: int):
        # bool é subclasse de int em Python, por isso é recusado à parte
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise DadoInvalidoError("A idade do pet deve ser um número inteiro.")
        if valor < 0:
            raise DadoInvalidoError("A idade do pet não pode ser negativa.")
        self._idade = valor

    @property
    def status(self) -> str:
        # O status não tem setter: ele só muda pelas transições do State
        return self._estado.nome

    @property
    def adotador(self):
        return self._adotador

    def esta_disponivel(self) -> bool:
        return self.status == StatusPet.DISPONIVEL.value

    # ---------- State: o pet delega para o estado atual ----------

    def iniciar_analise(self):
        self._estado.iniciar_analise(self)

    def adotar(self, adotador):
        self._estado.adotar(self, adotador)

    def cancelar_analise(self):
        self._estado.cancelar(self)

    def devolver(self):
        self._estado.devolver(self)

    def _mudar_estado(self, novo_estado, adotador=None):
        # Usado apenas pelas classes de estado (pet_state.py) para trocar o estado
        self._estado = novo_estado
        self._adotador = adotador

    # ---------- métodos abstratos (cada espécie implementa) ----------

    @property
    @abstractmethod
    def especie(self) -> str:
        pass

    @abstractmethod
    def emitir_som(self) -> str:
        pass

    @abstractmethod
    def cuidados_basicos(self) -> str:
        pass

    @abstractmethod
    def descrever(self) -> str:
        pass

    def _descricao_basica(self) -> str:
        # Parte comum da descrição, reaproveitada pelas subclasses
        return (
            f"#{self.id} {self.nome} ({self.especie}) | Raça: {self.raca} | "
            f"{self.genero.value} | {self.idade} ano(s) | Status: {self.status}"
        )
