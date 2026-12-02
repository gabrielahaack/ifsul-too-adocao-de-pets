import unittest
from datetime import date

from src.excecoes import TransicaoInvalidaError
from src.models.adotador import Adotador
from src.patterns.pet_factory import PetFactory


class TestEstadosDoPet(unittest.TestCase):

    def setUp(self):
        self.pet = PetFactory.criar_pet("gato", {
            "nome": "Mimi", "raca": "SRD", "genero": "F", "idade": 2, "castrado": True})
        self.adotador = Adotador("529.982.247-25", "Ana", "(53) 99999-1234",
                                 "ana@email.com", date(1990, 1, 1), "Pelotas", "RS")

    def test_pet_comeca_disponivel(self):
        self.assertEqual(self.pet.status, "Disponível")
        self.assertTrue(self.pet.esta_disponivel())

    def test_fluxo_completo_de_adocao(self):
        self.pet.iniciar_analise()
        self.assertEqual(self.pet.status, "Em análise")
        self.pet.adotar(self.adotador)
        self.assertEqual(self.pet.status, "Adotado")
        self.assertIs(self.pet.adotador, self.adotador)

    def test_cancelar_analise_volta_para_disponivel(self):
        self.pet.iniciar_analise()
        self.pet.cancelar_analise()
        self.assertEqual(self.pet.status, "Disponível")

    def test_devolver_pet_adotado(self):
        self.pet.iniciar_analise()
        self.pet.adotar(self.adotador)
        self.pet.devolver()
        self.assertEqual(self.pet.status, "Disponível")
        self.assertIsNone(self.pet.adotador)

    def test_nao_adota_direto_de_disponivel(self):
        with self.assertRaises(TransicaoInvalidaError):
            self.pet.adotar(self.adotador)

    def test_nao_devolve_pet_disponivel(self):
        with self.assertRaises(TransicaoInvalidaError):
            self.pet.devolver()

    def test_nao_inicia_analise_duas_vezes(self):
        self.pet.iniciar_analise()
        with self.assertRaises(TransicaoInvalidaError):
            self.pet.iniciar_analise()

    def test_nao_cancela_pet_adotado(self):
        self.pet.iniciar_analise()
        self.pet.adotar(self.adotador)
        with self.assertRaises(TransicaoInvalidaError):
            self.pet.cancelar_analise()

    def test_status_nao_pode_ser_alterado_diretamente(self):
        # Encapsulamento: status não tem setter
        with self.assertRaises(AttributeError):
            self.pet.status = "Adotado"


if __name__ == "__main__":
    unittest.main()
