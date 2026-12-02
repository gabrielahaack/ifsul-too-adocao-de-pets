import unittest

from src.excecoes import DadoInvalidoError, EspecieDesconhecidaError
from src.models.cachorro import Cachorro
from src.models.enums import Genero, Porte
from src.models.gato import Gato
from src.models.passaro import Passaro
from src.models.pet import Pet
from src.patterns.pet_factory import PetFactory


class TestPetFactory(unittest.TestCase):

    def test_cria_cachorro(self):
        pet = PetFactory.criar_pet("cachorro", {
            "nome": "Rex", "raca": "SRD", "genero": "M", "idade": "3", "porte": "g"})
        self.assertIsInstance(pet, Cachorro)
        self.assertEqual(pet.porte, Porte.GRANDE)
        self.assertEqual(pet.genero, Genero.MACHO)
        self.assertEqual(pet.idade, 3)

    def test_cria_gato(self):
        pet = PetFactory.criar_pet("gato", {
            "nome": "Mimi", "raca": "Siamês", "genero": "F", "idade": 2, "castrado": "s"})
        self.assertIsInstance(pet, Gato)
        self.assertTrue(pet.castrado)

    def test_cria_passaro_aceitando_acento(self):
        pet = PetFactory.criar_pet("Pássaro", {
            "nome": "Loro", "raca": "Papagaio", "genero": "macho", "idade": 10,
            "pode_falar": "n"})
        self.assertIsInstance(pet, Passaro)
        self.assertFalse(pet.pode_falar)

    def test_especie_desconhecida(self):
        with self.assertRaises(EspecieDesconhecidaError):
            PetFactory.criar_pet("tartaruga", {"nome": "Tuga"})

    def test_campo_especifico_invalido(self):
        with self.assertRaises(DadoInvalidoError):
            PetFactory.criar_pet("cachorro", {
                "nome": "Rex", "raca": "SRD", "genero": "M", "idade": 3, "porte": "gigante"})
        with self.assertRaises(DadoInvalidoError):
            PetFactory.criar_pet("gato", {
                "nome": "Mimi", "raca": "SRD", "genero": "F", "idade": 2, "castrado": "talvez"})

    def test_dados_comuns_invalidos(self):
        with self.assertRaises(DadoInvalidoError):
            PetFactory.criar_pet("gato", {
                "nome": "", "raca": "SRD", "genero": "F", "idade": 2, "castrado": "s"})
        with self.assertRaises(DadoInvalidoError):
            PetFactory.criar_pet("gato", {
                "nome": "Mimi", "raca": "SRD", "genero": "F", "idade": -1, "castrado": "s"})
        with self.assertRaises(DadoInvalidoError):
            PetFactory.criar_pet("gato", {
                "nome": "Mimi", "raca": "SRD", "genero": "X", "idade": 2, "castrado": "s"})

    def test_pet_e_abstrata(self):
        with self.assertRaises(TypeError):
            Pet("Genérico", "SRD", Genero.MACHO, 1)


if __name__ == "__main__":
    unittest.main()
