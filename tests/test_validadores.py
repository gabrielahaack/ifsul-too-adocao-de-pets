import unittest
from datetime import date

from src.excecoes import DadoInvalidoError
from src.utils import validadores


class TestValidadores(unittest.TestCase):

    def test_cpf_valido_com_e_sem_pontuacao(self):
        self.assertTrue(validadores.validar_cpf("529.982.247-25"))
        self.assertTrue(validadores.validar_cpf("11144477735"))

    def test_cpf_com_digito_errado(self):
        self.assertFalse(validadores.validar_cpf("529.982.247-24"))
        self.assertFalse(validadores.validar_cpf("123.456.789-00"))

    def test_cpf_com_digitos_repetidos(self):
        self.assertFalse(validadores.validar_cpf("111.111.111-11"))

    def test_cpf_com_tamanho_ou_caracteres_errados(self):
        self.assertFalse(validadores.validar_cpf("1234567890"))
        self.assertFalse(validadores.validar_cpf("abc.982.247-25"))
        self.assertFalse(validadores.validar_cpf(""))

    def test_telefone(self):
        self.assertTrue(validadores.validar_telefone("(53) 99999-1234"))
        self.assertTrue(validadores.validar_telefone("5332221100"))
        self.assertFalse(validadores.validar_telefone("99999"))
        self.assertFalse(validadores.validar_telefone("(53) 9999A-1234"))

    def test_email(self):
        self.assertTrue(validadores.validar_email("ana@email.com"))
        self.assertFalse(validadores.validar_email("anaemail.com"))
        self.assertFalse(validadores.validar_email("ana@email"))
        self.assertFalse(validadores.validar_email("ana @email.com"))
        self.assertFalse(validadores.validar_email("@email.com"))

    def test_converter_data(self):
        self.assertEqual(validadores.converter_data("15/03/1990"), date(1990, 3, 15))
        with self.assertRaises(DadoInvalidoError):
            validadores.converter_data("31/02/2000")
        with self.assertRaises(DadoInvalidoError):
            validadores.converter_data("1990-03-15")

    def test_calcular_idade_antes_e_depois_do_aniversario(self):
        nascimento = date(2000, 6, 10)
        self.assertEqual(validadores.calcular_idade(nascimento, date(2020, 6, 9)), 19)
        self.assertEqual(validadores.calcular_idade(nascimento, date(2020, 6, 10)), 20)


if __name__ == "__main__":
    unittest.main()
