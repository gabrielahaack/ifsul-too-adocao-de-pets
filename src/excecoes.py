"""Exceções do domínio do sistema de adoção.

Todas herdam de ErroDominio, assim a CLI consegue capturar qualquer erro
"esperado" com um único except e mostrar só a mensagem para o usuário.
"""


class ErroDominio(Exception):
    """Classe base para os erros de regra do sistema."""


class DadoInvalidoError(ErroDominio):
    """Algum dado informado não passou na validação (CPF, nome, idade...)."""


class EspecieDesconhecidaError(ErroDominio):
    """A Factory recebeu uma espécie que ela não sabe criar."""


class TransicaoInvalidaError(ErroDominio):
    """Tentativa de mudar o estado do pet de um jeito não permitido."""


class RegraNegocioError(ErroDominio):
    """Uma regra de negócio foi violada (ex.: adotar pet indisponível)."""
