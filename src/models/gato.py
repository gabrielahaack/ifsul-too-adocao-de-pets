from src.excecoes import DadoInvalidoError
from src.models.enums import Genero
from src.models.pet import Pet


class Gato(Pet):
    """Herança: Gato é um Pet e acrescenta o atributo castrado."""

    def __init__(self, nome: str, raca: str, genero: Genero, idade: int, castrado: bool):
        super().__init__(nome, raca, genero, idade)
        self.castrado = castrado

    @property
    def castrado(self) -> bool:
        return self._castrado

    @castrado.setter
    def castrado(self, valor: bool):
        if not isinstance(valor, bool):
            raise DadoInvalidoError("O campo 'castrado' deve ser sim ou não.")
        self._castrado = valor

    @property
    def especie(self) -> str:
        return "Gato"

    def emitir_som(self) -> str:
        return "Miau"

    def cuidados_basicos(self) -> str:
        cuidados = "Caixa de areia limpa, arranhador e vacinas em dia."
        if not self.castrado:
            cuidados += " Recomenda-se a castração."
        return cuidados

    def descrever(self) -> str:
        if self.castrado:
            texto_castrado = "Sim"
        else:
            texto_castrado = "Não"
        return f"{self._descricao_basica()} | Castrado: {texto_castrado}"
