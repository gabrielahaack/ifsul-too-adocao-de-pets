from datetime import date

from src.excecoes import DadoInvalidoError
from src.utils import validadores

IDADE_MINIMA = 18


class Adotador:
    """Pessoa física que pode adotar pets.

    Encapsulamento: o CPF é validado na criação e não tem setter (não muda
    depois). Os outros dados têm setters que validam antes de guardar.
    """

    def __init__(self, cpf: str, nome: str, telefone: str, email: str,
                 data_nascimento: date, cidade: str, uf: str):
        if not validadores.validar_cpf(cpf):
            raise DadoInvalidoError("CPF inválido.")
        self._cpf = validadores.somente_digitos(cpf)
        self.nome = nome
        self.telefone = telefone
        self.email = email
        self.data_nascimento = data_nascimento
        self.cidade = cidade
        self.uf = uf

    @property
    def cpf(self) -> str:
        return self._cpf

    @property
    def cpf_formatado(self) -> str:
        return validadores.formatar_cpf(self._cpf)

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str):
        if not validadores.texto_preenchido(valor):
            raise DadoInvalidoError("O nome do adotador não pode ficar vazio.")
        self._nome = valor.strip()

    @property
    def telefone(self) -> str:
        return self._telefone

    @telefone.setter
    def telefone(self, valor: str):
        if not validadores.validar_telefone(valor):
            raise DadoInvalidoError("Telefone inválido. Use DDD + número, ex.: (53) 99999-1234.")
        self._telefone = valor.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, valor: str):
        if not validadores.validar_email(valor):
            raise DadoInvalidoError("E-mail inválido. Exemplo válido: nome@email.com.")
        self._email = valor.strip()

    @property
    def data_nascimento(self) -> date:
        return self._data_nascimento

    @data_nascimento.setter
    def data_nascimento(self, valor: date):
        if not isinstance(valor, date):
            raise DadoInvalidoError("Data de nascimento inválida.")
        # Regra de negócio: só maiores de 18 anos podem adotar
        if validadores.calcular_idade(valor) < IDADE_MINIMA:
            raise DadoInvalidoError("O adotador precisa ser maior de 18 anos.")
        self._data_nascimento = valor

    @property
    def idade(self) -> int:
        return validadores.calcular_idade(self._data_nascimento)

    @property
    def cidade(self) -> str:
        return self._cidade

    @cidade.setter
    def cidade(self, valor: str):
        if not validadores.texto_preenchido(valor):
            raise DadoInvalidoError("A cidade não pode ficar vazia.")
        self._cidade = valor.strip()

    @property
    def uf(self) -> str:
        return self._uf

    @uf.setter
    def uf(self, valor: str):
        if not validadores.validar_uf(valor):
            raise DadoInvalidoError("UF inválida. Use a sigla do estado, ex.: RS.")
        self._uf = valor.strip().upper()

    def descrever(self) -> str:
        return (
            f"{self.nome} | CPF: {self.cpf_formatado} | {self.idade} anos | "
            f"Tel.: {self.telefone} | {self.email} | {self.cidade}/{self.uf}"
        )
