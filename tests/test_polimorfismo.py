import unittest

from src.patterns.pet_factory import PetFactory


class TestPolimorfismo(unittest.TestCase):

    def setUp(self):
        self.pets = [
            PetFactory.criar_pet("cachorro", {
                "nome": "Rex", "raca": "SRD", "genero": "M", "idade": 3, "porte": "M"}),
            PetFactory.criar_pet("gato", {
                "nome": "Mimi", "raca": "SRD", "genero": "F", "idade": 2, "castrado": "s"}),
            PetFactory.criar_pet("passaro", {
                "nome": "Piu", "raca": "Calopsita", "genero": "F", "idade": 1,
                "pode_falar": "n"}),
        ]

    def test_cada_especie_emite_seu_som(self):
        sons = []
        for pet in self.pets:
            sons.append(pet.emitir_som())
        self.assertEqual(sons, ["Au au", "Miau", "Piu piu"])

    def test_passaro_que_fala(self):
        loro = PetFactory.criar_pet("passaro", {
            "nome": "Loro", "raca": "Papagaio", "genero": "M", "idade": 10,
            "pode_falar": "s"})
        self.assertIn("Olá", loro.emitir_som())

    def test_descrever_mostra_atributo_especifico(self):
        self.assertIn("Porte: Médio", self.pets[0].descrever())
        self.assertIn("Castrado: Sim", self.pets[1].descrever())
        self.assertIn("Pode falar: Não", self.pets[2].descrever())

    def test_cuidados_basicos_diferentes(self):
        cuidados = []
        for pet in self.pets:
            cuidados.append(pet.cuidados_basicos())
        self.assertEqual(len(set(cuidados)), 3)


if __name__ == "__main__":
    unittest.main()
