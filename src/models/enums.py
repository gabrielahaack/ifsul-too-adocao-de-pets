from enum import Enum


class Genero(Enum):
    MACHO = "Macho"
    FEMEA = "Fêmea"


class Porte(Enum):
    PEQUENO = "Pequeno"
    MEDIO = "Médio"
    GRANDE = "Grande"


class StatusPet(Enum):
    DISPONIVEL = "Disponível"
    EM_ANALISE = "Em análise"
    ADOTADO = "Adotado"
