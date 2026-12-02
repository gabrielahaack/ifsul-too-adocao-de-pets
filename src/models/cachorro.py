from src.excecoes import DadoInvalidoError
from src.models.enums import Genero, Porte
from src.models.pet import Pet


class Cachorro(Pet):
    """Herança: Cachorro é um Pet e acrescenta o atributo porte."""

    def __init__(self, nome: str, raca: str, genero: Genero, idade: int, porte: Porte):
        super().__init__(nome, raca, genero, idade)
        self.porte = porte

    @property
    def porte(self) -> Porte:
        return self._porte

    @porte.setter
    def porte(self, valor: Porte):
        if not isinstance(valor, Porte):
            raise DadoInvalidoError("Porte inválido. Use Pequeno, Médio ou Grande.")
        self._porte = valor

    @property
    def especie(self) -> str:
        return "Cachorro"

    # Polimorfismo: cada espécie responde do seu jeito ao mesmo método
    def emitir_som(self) -> str:
        return "Au au"

    def cuidados_basicos(self) -> str:
        cuidados = "Passeios diários, vacinas em dia e vermífugo."
        if self.porte == Porte.GRANDE:
            cuidados += " Precisa de bastante espaço para se exercitar."
        return cuidados

    def descrever(self) -> str:
        return f"{self._descricao_basica()} | Porte: {self.porte.value}"
