from src.excecoes import DadoInvalidoError
from src.models.enums import Genero
from src.models.pet import Pet


class Passaro(Pet):
    """Herança: Passaro é um Pet e acrescenta o atributo pode_falar."""

    def __init__(self, nome: str, raca: str, genero: Genero, idade: int, pode_falar: bool):
        super().__init__(nome, raca, genero, idade)
        self.pode_falar = pode_falar

    @property
    def pode_falar(self) -> bool:
        return self._pode_falar

    @pode_falar.setter
    def pode_falar(self, valor: bool):
        if not isinstance(valor, bool):
            raise DadoInvalidoError("O campo 'pode falar' deve ser sim ou não.")
        self._pode_falar = valor

    @property
    def especie(self) -> str:
        return "Pássaro"

    def emitir_som(self) -> str:
        if self.pode_falar:
            return "Piu piu! Olá!"
        return "Piu piu"

    def cuidados_basicos(self) -> str:
        return "Gaiola espaçosa e limpa, água fresca, alimentação com sementes e frutas."

    def descrever(self) -> str:
        if self.pode_falar:
            texto_falar = "Sim"
        else:
            texto_falar = "Não"
        return f"{self._descricao_basica()} | Pode falar: {texto_falar}"
