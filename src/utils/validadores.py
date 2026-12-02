"""Funções de validação usadas pelos modelos e pelo serviço."""

from datetime import date, datetime

from src.excecoes import DadoInvalidoError

UFS_VALIDAS = [
    "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS",
    "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC",
    "SP", "SE", "TO",
]


def somente_digitos(texto: str) -> str:
    resultado = ""
    for caractere in texto:
        if caractere.isdigit():
            resultado += caractere
    return resultado


def texto_preenchido(texto) -> bool:
    return isinstance(texto, str) and texto.strip() != ""


def _calcular_digito_cpf(numeros: str) -> int:
    # Multiplica cada dígito por um peso decrescente (10, 9, 8... ou 11, 10, 9...)
    # e usa o resto da divisão por 11 para descobrir o dígito verificador.
    peso = len(numeros) + 1
    soma = 0
    for digito in numeros:
        soma += int(digito) * peso
        peso -= 1
    resto = soma % 11
    if resto < 2:
        return 0
    return 11 - resto


def validar_cpf(cpf: str) -> bool:
    """Valida o CPF pelos dois dígitos verificadores.

    Aceita com ou sem pontuação (ex.: 529.982.247-25 ou 52998224725).
    """
    if not isinstance(cpf, str):
        return False

    for caractere in cpf:
        if not caractere.isdigit() and caractere not in ".- ":
            return False

    numeros = somente_digitos(cpf)
    if len(numeros) != 11:
        return False

    # CPFs com todos os dígitos iguais (111.111.111-11) passam na conta,
    # mas não são válidos, então são recusados aqui.
    if numeros == numeros[0] * 11:
        return False

    # O 1º dígito verificador é calculado com os 9 primeiros números,
    # e o 2º com os 9 primeiros + o 1º dígito verificador.
    primeiro_digito = _calcular_digito_cpf(numeros[:9])
    segundo_digito = _calcular_digito_cpf(numeros[:9] + str(primeiro_digito))

    return numeros[9] == str(primeiro_digito) and numeros[10] == str(segundo_digito)


def formatar_cpf(cpf: str) -> str:
    numeros = somente_digitos(cpf)
    return f"{numeros[:3]}.{numeros[3:6]}.{numeros[6:9]}-{numeros[9:]}"


def validar_telefone(telefone: str) -> bool:
    """Formato básico: DDD + número, com 10 ou 11 dígitos.

    Aceita espaços, parênteses e hífen, ex.: (53) 99999-1234.
    """
    if not isinstance(telefone, str):
        return False
    for caractere in telefone:
        if not caractere.isdigit() and caractere not in "()- ":
            return False
    quantidade = len(somente_digitos(telefone))
    return quantidade == 10 or quantidade == 11


def validar_email(email: str) -> bool:
    """Formato básico: algo@dominio.ext, sem espaços."""
    if not isinstance(email, str):
        return False
    email = email.strip()
    if " " in email or email.count("@") != 1:
        return False

    usuario, dominio = email.split("@")
    if usuario == "" or "." not in dominio:
        return False
    if dominio.startswith(".") or dominio.endswith("."):
        return False
    return True


def validar_uf(uf: str) -> bool:
    return isinstance(uf, str) and uf.strip().upper() in UFS_VALIDAS


def converter_data(texto: str) -> date:
    """Converte 'dd/mm/aaaa' em date. Lança DadoInvalidoError se não conseguir."""
    try:
        return datetime.strptime(texto.strip(), "%d/%m/%Y").date()
    except (ValueError, AttributeError):
        raise DadoInvalidoError("Data inválida. Use o formato dd/mm/aaaa.")


def calcular_idade(data_nascimento: date, hoje: date = None) -> int:
    if hoje is None:
        hoje = date.today()
    idade = hoje.year - data_nascimento.year
    # Se ainda não fez aniversário este ano, tem um ano a menos
    if hoje.month < data_nascimento.month:
        idade -= 1
    elif hoje.month == data_nascimento.month and hoje.day < data_nascimento.day:
        idade -= 1
    return idade
