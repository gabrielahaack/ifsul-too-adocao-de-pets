import unittest

from src.data_seeder import DataSeeder
from src.patterns.pet_registry import PetRegistry
from src.services.adocao_service import AdocaoService


class TestDataSeeder(unittest.TestCase):

    def setUp(self):
        PetRegistry().resetar()
        self.servico = AdocaoService()
        DataSeeder(self.servico).popular()

    def test_quantidades(self):
        estatisticas = self.servico.estatisticas()
        self.assertEqual(estatisticas["total_pets"], 6)
        self.assertEqual(estatisticas["total_adotadores"], 4)

    def test_duas_especies_de_cada(self):
        por_especie = PetRegistry().contar_por_especie()
        self.assertEqual(por_especie, {"Cachorro": 2, "Gato": 2, "Pássaro": 2})

    def test_status_variados(self):
        por_status = PetRegistry().contar_por_status()
        self.assertEqual(por_status["Disponível"], 3)
        self.assertEqual(por_status["Em análise"], 1)
        self.assertEqual(por_status["Adotado"], 2)
        self.assertEqual(PetRegistry().total_disponiveis(), 3)

    def test_pets_adotados_tem_adotador(self):
        for pet in self.servico.listar_pets(status="Adotado"):
            self.assertIsNotNone(pet.adotador)


if __name__ == "__main__":
    unittest.main()
