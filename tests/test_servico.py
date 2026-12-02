import unittest
from datetime import date

from src.excecoes import DadoInvalidoError, RegraNegocioError
from src.patterns.pet_registry import PetRegistry
from src.services.adocao_service import AdocaoService

CPF_ANA = "529.982.247-25"
CPF_BRUNO = "111.444.777-35"


class TestAdocaoService(unittest.TestCase):

    def setUp(self):
        PetRegistry().resetar()
        self.servico = AdocaoService()

    def _cadastrar_ana(self):
        return self.servico.cadastrar_adotador(
            CPF_ANA, "Ana Souza", "(53) 99911-2233", "ana@email.com",
            "15/03/1990", "Pelotas", "RS")

    def _cadastrar_cachorro(self, nome="Rex"):
        return self.servico.cadastrar_pet("cachorro", {
            "nome": nome, "raca": "SRD", "genero": "M", "idade": 3, "porte": "M"})

    # ---------- cadastro de adotador ----------

    def test_cadastrar_adotador(self):
        adotador = self._cadastrar_ana()
        self.assertEqual(adotador.cpf, "52998224725")
        self.assertEqual(adotador.uf, "RS")
        self.assertEqual(len(self.servico.listar_adotadores()), 1)

    def test_cpf_duplicado_mesmo_com_formato_diferente(self):
        self._cadastrar_ana()
        with self.assertRaises(RegraNegocioError):
            self.servico.cadastrar_adotador(
                "52998224725", "Outra Ana", "(53) 99911-0000", "outra@email.com",
                "01/01/1980", "Pelotas", "RS")

    def test_cpf_invalido(self):
        with self.assertRaises(DadoInvalidoError):
            self.servico.cadastrar_adotador(
                "123.456.789-00", "Fulano", "(53) 99999-0000", "f@email.com",
                "01/01/1990", "Pelotas", "RS")

    def test_adotador_menor_de_idade(self):
        hoje = date.today()
        dezessete_anos = f"{hoje.day:02d}/{hoje.month:02d}/{hoje.year - 17}"
        if hoje.month == 2 and hoje.day == 29:
            dezessete_anos = f"28/02/{hoje.year - 17}"
        with self.assertRaises(DadoInvalidoError):
            self.servico.cadastrar_adotador(
                CPF_BRUNO, "Bruno", "(51) 98877-6655", "bruno@email.com",
                dezessete_anos, "Porto Alegre", "RS")

    def test_dados_invalidos_do_adotador(self):
        with self.assertRaises(DadoInvalidoError):
            self.servico.cadastrar_adotador(
                CPF_BRUNO, "   ", "(51) 98877-6655", "bruno@email.com",
                "01/01/1990", "Porto Alegre", "RS")
        with self.assertRaises(DadoInvalidoError):
            self.servico.cadastrar_adotador(
                CPF_BRUNO, "Bruno", "123", "bruno@email.com",
                "01/01/1990", "Porto Alegre", "RS")
        with self.assertRaises(DadoInvalidoError):
            self.servico.cadastrar_adotador(
                CPF_BRUNO, "Bruno", "(51) 98877-6655", "bruno.email.com",
                "01/01/1990", "Porto Alegre", "RS")
        with self.assertRaises(DadoInvalidoError):
            self.servico.cadastrar_adotador(
                CPF_BRUNO, "Bruno", "(51) 98877-6655", "bruno@email.com",
                "01/01/1990", "Porto Alegre", "XX")
        self.assertEqual(len(self.servico.listar_adotadores()), 0)

    # ---------- pets ----------

    def test_cadastrar_pet_gera_id(self):
        primeiro = self._cadastrar_cachorro("Rex")
        segundo = self._cadastrar_cachorro("Thor")
        self.assertEqual(primeiro.id, 1)
        self.assertEqual(segundo.id, 2)

    def test_listar_pets_com_filtros(self):
        self._cadastrar_cachorro("Rex")
        self.servico.cadastrar_pet("gato", {
            "nome": "Mimi", "raca": "SRD", "genero": "F", "idade": 2, "castrado": "s"})
        self._cadastrar_ana()
        self.servico.adotar_pet(1, CPF_ANA)

        self.assertEqual(len(self.servico.listar_pets()), 2)
        self.assertEqual(len(self.servico.listar_pets(especie="Gato")), 1)
        self.assertEqual(len(self.servico.listar_pets(status="Adotado")), 1)
        self.assertEqual(len(self.servico.listar_pets(especie="Gato", status="Adotado")), 0)

    # ---------- adoção ----------

    def test_adotar_pet(self):
        pet = self._cadastrar_cachorro()
        adotador = self._cadastrar_ana()
        self.servico.adotar_pet(pet.id, CPF_ANA)
        self.assertEqual(pet.status, "Adotado")
        self.assertIs(pet.adotador, adotador)

    def test_adotar_pet_indisponivel(self):
        pet = self._cadastrar_cachorro()
        self._cadastrar_ana()
        self.servico.adotar_pet(pet.id, CPF_ANA)
        with self.assertRaises(RegraNegocioError):
            self.servico.adotar_pet(pet.id, CPF_ANA)

    def test_adotar_pet_em_analise(self):
        pet = self._cadastrar_cachorro()
        self._cadastrar_ana()
        self.servico.iniciar_analise(pet.id)
        with self.assertRaises(RegraNegocioError):
            self.servico.adotar_pet(pet.id, CPF_ANA)

    def test_adotar_pet_ou_adotador_inexistente(self):
        self._cadastrar_cachorro()
        self._cadastrar_ana()
        with self.assertRaises(RegraNegocioError):
            self.servico.adotar_pet(99, CPF_ANA)
        with self.assertRaises(RegraNegocioError):
            self.servico.adotar_pet(1, CPF_BRUNO)

    # ---------- exclusão ----------

    def test_excluir_adotador_devolve_os_pets(self):
        rex = self._cadastrar_cachorro("Rex")
        thor = self._cadastrar_cachorro("Thor")
        self._cadastrar_ana()
        self.servico.adotar_pet(rex.id, CPF_ANA)
        self.servico.adotar_pet(thor.id, CPF_ANA)

        devolvidos = self.servico.excluir_adotador(CPF_ANA)

        self.assertEqual(len(devolvidos), 2)
        self.assertEqual(rex.status, "Disponível")
        self.assertIsNone(rex.adotador)
        self.assertEqual(thor.status, "Disponível")
        self.assertEqual(len(self.servico.listar_adotadores()), 0)

    def test_excluir_adotador_sem_pets(self):
        self._cadastrar_ana()
        devolvidos = self.servico.excluir_adotador(CPF_ANA)
        self.assertEqual(devolvidos, [])

    def test_excluir_adotador_inexistente(self):
        with self.assertRaises(RegraNegocioError):
            self.servico.excluir_adotador(CPF_BRUNO)


if __name__ == "__main__":
    unittest.main()
