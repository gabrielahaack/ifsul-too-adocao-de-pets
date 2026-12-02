from src.excecoes import DadoInvalidoError, RegraNegocioError
from src.models.adotador import Adotador
from src.patterns.pet_factory import PetFactory
from src.patterns.pet_registry import PetRegistry
from src.utils import validadores


class AdocaoService:
    """Regras de negócio do sistema (cadastrar, listar, adotar, excluir).

    A CLI só conversa com o usuário e chama estes métodos. Os dados ficam
    no PetRegistry (Singleton) e os pets são criados pela PetFactory.
    """

    def __init__(self):
        self._registry = PetRegistry()

    # ---------- pets ----------

    def cadastrar_pet(self, especie: str, dados: dict):
        pet = PetFactory.criar_pet(especie, dados)
        return self._registry.adicionar_pet(pet)

    def buscar_pet(self, id_pet: int):
        pet = self._registry.buscar_pet(id_pet)
        if pet is None:
            raise RegraNegocioError(f"Nenhum pet encontrado com o id {id_pet}.")
        return pet

    def listar_pets(self, especie: str = None, status: str = None) -> list:
        """Lista os pets. Os filtros são opcionais (None = sem filtro)."""
        resultado = []
        for pet in self._registry.listar_pets():
            if especie is not None and pet.especie != especie:
                continue
            if status is not None and pet.status != status:
                continue
            resultado.append(pet)
        return resultado

    def listar_pets_do_adotador(self, cpf: str) -> list:
        adotador = self.buscar_adotador(cpf)
        return self._registry.listar_pets_do_adotador(adotador)

    # ---------- adotadores ----------

    def cadastrar_adotador(self, cpf: str, nome: str, telefone: str, email: str,
                           data_nascimento: str, cidade: str, uf: str):
        if not validadores.validar_cpf(cpf):
            raise DadoInvalidoError("CPF inválido.")
        if self._registry.existe_cpf(validadores.somente_digitos(cpf)):
            raise RegraNegocioError("Já existe um adotador cadastrado com este CPF.")

        data = validadores.converter_data(data_nascimento)
        adotador = Adotador(cpf, nome, telefone, email, data, cidade, uf)
        return self._registry.adicionar_adotador(adotador)

    def buscar_adotador(self, cpf: str):
        adotador = self._registry.buscar_adotador(validadores.somente_digitos(cpf))
        if adotador is None:
            raise RegraNegocioError("Nenhum adotador encontrado com este CPF.")
        return adotador

    def listar_adotadores(self) -> list:
        return self._registry.listar_adotadores()

    def excluir_adotador(self, cpf: str) -> list:
        """Exclui o adotador e devolve ao abrigo os pets que eram dele.

        Retorna a lista de pets devolvidos, para a CLI avisar o usuário.
        """
        adotador = self.buscar_adotador(cpf)
        pets_devolvidos = self._registry.listar_pets_do_adotador(adotador)
        for pet in pets_devolvidos:
            pet.devolver()  # State: Adotado -> Disponível
        self._registry.remover_adotador(adotador.cpf)
        return pets_devolvidos

    # ---------- adoção (usa o State) ----------

    def adotar_pet(self, id_pet: int, cpf: str):
        pet = self.buscar_pet(id_pet)
        adotador = self.buscar_adotador(cpf)

        if not pet.esta_disponivel():
            raise RegraNegocioError(
                f"O pet '{pet.nome}' não está disponível para adoção "
                f"(status atual: {pet.status})."
            )

        # O fluxo passa pelos estados: Disponível -> Em análise -> Adotado.
        # A análise é aprovada na hora, mas aqui poderiam entrar outras
        # verificações (ex.: entrevista com o adotador).
        pet.iniciar_analise()
        pet.adotar(adotador)
        return pet

    def iniciar_analise(self, id_pet: int):
        pet = self.buscar_pet(id_pet)
        pet.iniciar_analise()
        return pet

    def cancelar_analise(self, id_pet: int):
        pet = self.buscar_pet(id_pet)
        pet.cancelar_analise()
        return pet

    def desfazer_adocao(self, id_pet: int):
        pet = self.buscar_pet(id_pet)
        pet.devolver()
        return pet

    # ---------- estatísticas ----------

    def estatisticas(self) -> dict:
        return self._registry.estatisticas()
