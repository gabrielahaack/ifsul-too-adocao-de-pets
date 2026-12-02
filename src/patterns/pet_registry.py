"""Padrão Singleton: um único registro de dados para o sistema inteiro.

Como os dados ficam só em memória, todos (serviço, CLI, testes) precisam
enxergar as MESMAS listas de pets e adotadores. O Singleton garante isso:
toda vez que alguém faz PetRegistry(), recebe a mesma instância.
"""

from src.models.enums import StatusPet


class PetRegistry:
    # Guarda a instância única. Começa vazia e é criada no primeiro uso.
    _instancia = None

    def __new__(cls):
        # __new__ é quem cria o objeto. Se já existe uma instância,
        # devolvemos ela em vez de criar outra.
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia._inicializar()
        return cls._instancia

    def _inicializar(self):
        self._pets = {}          # id do pet -> objeto Pet
        self._adotadores = {}    # cpf (só dígitos) -> objeto Adotador
        self._proximo_id_pet = 1

    def resetar(self):
        """Apaga todos os dados. Usado principalmente nos testes."""
        self._inicializar()

    # ---------- pets ----------

    def adicionar_pet(self, pet):
        # O id é gerado aqui, de forma sequencial
        pet.definir_id(self._proximo_id_pet)
        self._pets[pet.id] = pet
        self._proximo_id_pet += 1
        return pet

    def buscar_pet(self, id_pet: int):
        return self._pets.get(id_pet)

    def listar_pets(self) -> list:
        return list(self._pets.values())

    def listar_pets_do_adotador(self, adotador) -> list:
        pets_do_adotador = []
        for pet in self._pets.values():
            if pet.adotador is adotador:
                pets_do_adotador.append(pet)
        return pets_do_adotador

    # ---------- adotadores ----------

    def adicionar_adotador(self, adotador):
        self._adotadores[adotador.cpf] = adotador
        return adotador

    def buscar_adotador(self, cpf: str):
        return self._adotadores.get(cpf)

    def existe_cpf(self, cpf: str) -> bool:
        return cpf in self._adotadores

    def remover_adotador(self, cpf: str):
        return self._adotadores.pop(cpf, None)

    def listar_adotadores(self) -> list:
        return list(self._adotadores.values())

    # ---------- contagens e estatísticas ----------

    def contar_por_status(self) -> dict:
        contagem = {}
        for status in StatusPet:
            contagem[status.value] = 0
        for pet in self._pets.values():
            contagem[pet.status] += 1
        return contagem

    def contar_por_especie(self) -> dict:
        contagem = {"Cachorro": 0, "Gato": 0, "Pássaro": 0}
        for pet in self._pets.values():
            contagem[pet.especie] += 1
        return contagem

    def total_disponiveis(self) -> int:
        return self.contar_por_status()[StatusPet.DISPONIVEL.value]

    def estatisticas(self) -> dict:
        return {
            "total_pets": len(self._pets),
            "total_adotadores": len(self._adotadores),
            "disponiveis": self.total_disponiveis(),
            "por_status": self.contar_por_status(),
            "por_especie": self.contar_por_especie(),
        }
