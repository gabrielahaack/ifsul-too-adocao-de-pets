import unittest

from src.patterns.pet_factory import PetFactory
from src.patterns.pet_registry import PetRegistry


class TestPetRegistrySingleton(unittest.TestCase):

    def setUp(self):
        PetRegistry().resetar()

    def test_sempre_retorna_a_mesma_instancia(self):
        primeiro = PetRegistry()
        segundo = PetRegistry()
        self.assertIs(primeiro, segundo)

    def test_dados_compartilhados_entre_referencias(self):
        pet = PetFactory.criar_pet("cachorro", {
            "nome": "Rex", "raca": "SRD", "genero": "M", "idade": 3, "porte": "P"})
        PetRegistry().adicionar_pet(pet)
        self.assertEqual(len(PetRegistry().listar_pets()), 1)
        self.assertIs(PetRegistry().buscar_pet(1), pet)

    def test_ids_sao_sequenciais(self):
        registry = PetRegistry()
        for nome in ["A", "B", "C"]:
            pet = PetFactory.criar_pet("gato", {
                "nome": nome, "raca": "SRD", "genero": "F", "idade": 1, "castrado": True})
            registry.adicionar_pet(pet)
        ids = []
        for pet in registry.listar_pets():
            ids.append(pet.id)
        self.assertEqual(ids, [1, 2, 3])

    def test_resetar_limpa_os_dados_e_reinicia_ids(self):
        registry = PetRegistry()
        pet = PetFactory.criar_pet("gato", {
            "nome": "Mimi", "raca": "SRD", "genero": "F", "idade": 1, "castrado": True})
        registry.adicionar_pet(pet)
        registry.resetar()
        self.assertEqual(len(registry.listar_pets()), 0)
        self.assertIs(registry, PetRegistry())

        novo = PetFactory.criar_pet("gato", {
            "nome": "Tom", "raca": "SRD", "genero": "M", "idade": 1, "castrado": False})
        registry.adicionar_pet(novo)
        self.assertEqual(novo.id, 1)


if __name__ == "__main__":
    unittest.main()
