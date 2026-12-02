"""Padrão Factory: centraliza a criação dos pets.

Quem usa (CLI, DataSeeder, serviço) só informa a espécie e um dicionário de
dados. A Factory decide qual classe instanciar, converte os textos digitados
(ex.: "s" -> True, "g" -> Porte.GRANDE) e valida os campos de cada espécie.
Se um dia surgir uma nova espécie, só este arquivo precisa mudar.
"""

from src.excecoes import DadoInvalidoError, EspecieDesconhecidaError
from src.models.cachorro import Cachorro
from src.models.enums import Genero, Porte
from src.models.gato import Gato
from src.models.passaro import Passaro


class PetFactory:
    ESPECIES = ["cachorro", "gato", "passaro"]

    @staticmethod
    def criar_pet(especie: str, dados: dict):
        especie = PetFactory._normalizar_especie(especie)

        nome = dados.get("nome")
        raca = dados.get("raca")
        genero = PetFactory._converter_genero(dados.get("genero"))
        idade = PetFactory._converter_idade(dados.get("idade"))

        if especie == "cachorro":
            porte = PetFactory._converter_porte(dados.get("porte"))
            return Cachorro(nome, raca, genero, idade, porte)
        elif especie == "gato":
            castrado = PetFactory._converter_sim_nao(dados.get("castrado"), "castrado")
            return Gato(nome, raca, genero, idade, castrado)
        else:
            pode_falar = PetFactory._converter_sim_nao(dados.get("pode_falar"), "pode falar")
            return Passaro(nome, raca, genero, idade, pode_falar)

    @staticmethod
    def _normalizar_especie(especie) -> str:
        if not isinstance(especie, str):
            raise EspecieDesconhecidaError("Espécie não informada.")
        texto = especie.strip().lower()
        if texto == "pássaro":
            texto = "passaro"
        if texto not in PetFactory.ESPECIES:
            raise EspecieDesconhecidaError(
                f"Espécie '{especie}' desconhecida. Use: cachorro, gato ou passaro."
            )
        return texto

    @staticmethod
    def _converter_genero(valor) -> Genero:
        if isinstance(valor, Genero):
            return valor
        if isinstance(valor, str):
            texto = valor.strip().lower()
            if texto in ["m", "macho"]:
                return Genero.MACHO
            if texto in ["f", "femea", "fêmea"]:
                return Genero.FEMEA
        raise DadoInvalidoError("Gênero inválido. Use M (Macho) ou F (Fêmea).")

    @staticmethod
    def _converter_idade(valor) -> int:
        if isinstance(valor, int) and not isinstance(valor, bool):
            return valor
        if isinstance(valor, str):
            texto = valor.strip()
            try:
                return int(texto)
            except ValueError:
                pass
        raise DadoInvalidoError("A idade do pet deve ser um número inteiro.")

    @staticmethod
    def _converter_porte(valor) -> Porte:
        if isinstance(valor, Porte):
            return valor
        if isinstance(valor, str):
            texto = valor.strip().lower()
            if texto in ["p", "pequeno"]:
                return Porte.PEQUENO
            if texto in ["m", "medio", "médio"]:
                return Porte.MEDIO
            if texto in ["g", "grande"]:
                return Porte.GRANDE
        raise DadoInvalidoError("Porte inválido. Use P (Pequeno), M (Médio) ou G (Grande).")

    @staticmethod
    def _converter_sim_nao(valor, campo: str) -> bool:
        if isinstance(valor, bool):
            return valor
        if isinstance(valor, str):
            texto = valor.strip().lower()
            if texto in ["s", "sim"]:
                return True
            if texto in ["n", "nao", "não"]:
                return False
        raise DadoInvalidoError(f"Valor inválido para '{campo}'. Responda S ou N.")
