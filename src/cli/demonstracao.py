"""Roteiro automático (sem interação) para a apresentação: python main.py --demo"""

from src.cli.menu import texto_estatisticas
from src.data_seeder import DataSeeder
from src.excecoes import ErroDominio
from src.patterns.pet_registry import PetRegistry
from src.services.adocao_service import AdocaoService


def titulo(texto: str):
    print()
    print("=" * 60)
    print(texto)
    print("=" * 60)


def listar(servico):
    for pet in servico.listar_pets():
        print(pet.descrever())
        if pet.adotador is not None:
            print(f"    Adotado por: {pet.adotador.nome}")


def executar_demonstracao():
    PetRegistry().resetar()
    servico = AdocaoService()

    titulo("1) Carregando dados de exemplo (DataSeeder)")
    DataSeeder(servico).popular()
    print(texto_estatisticas(servico.estatisticas()))

    titulo("2) Listagem de todos os pets")
    listar(servico)

    titulo("3) Polimorfismo: cada pet emite seu próprio som")
    for pet in servico.listar_pets():
        print(f"{pet.nome} ({pet.especie}): {pet.emitir_som()}")

    titulo("4) Filtro: só gatos / só pets disponíveis")
    for pet in servico.listar_pets(especie="Gato"):
        print(pet.descrever())
    print("-" * 60)
    for pet in servico.listar_pets(status="Disponível"):
        print(pet.descrever())

    titulo("5) Adoção válida: Luna (#2) para Bruno")
    pet = servico.buscar_pet(2)
    print(f"Status antes: {pet.status}")
    servico.adotar_pet(2, "111.444.777-35")
    print(f"Status depois: {pet.status} (passou por 'Em análise' no caminho)")
    print(f"Adotado por: {pet.adotador.nome}")

    titulo("6) Tentativas inválidas (o sistema mostra o erro e continua)")
    print("- Adotar Rex (#1), que já foi adotado")
    try:
        servico.adotar_pet(1, "390.533.447-05")
    except ErroDominio as erro:
        print(f"    [ERRO] {erro}")

    print("- Devolver Mimi (#3), que está disponível (transição inválida no State)")
    try:
        servico.desfazer_adocao(3)
    except ErroDominio as erro:
        print(f"    [ERRO] {erro}")

    print("- Cadastrar adotador com CPF inválido")
    try:
        servico.cadastrar_adotador("123.456.789-00", "Fulano", "(53) 99999-0000",
                                   "fulano@email.com", "01/01/1990", "Pelotas", "RS")
    except ErroDominio as erro:
        print(f"    [ERRO] {erro}")

    print("- Cadastrar adotador menor de idade")
    try:
        servico.cadastrar_adotador("714.602.380-01", "Joãozinho", "(53) 99999-0000",
                                   "joao@email.com", "01/01/2015", "Pelotas", "RS")
    except ErroDominio as erro:
        print(f"    [ERRO] {erro}")

    print("- Cadastrar pet de espécie desconhecida (Factory)")
    try:
        servico.cadastrar_pet("tartaruga", {"nome": "Tuga"})
    except ErroDominio as erro:
        print(f"    [ERRO] {erro}")

    print("- Cadastrar pet com idade negativa")
    try:
        servico.cadastrar_pet("gato", {"nome": "Bob", "raca": "SRD", "genero": "M",
                                       "idade": -1, "castrado": "s"})
    except ErroDominio as erro:
        print(f"    [ERRO] {erro}")

    titulo("7) Excluindo a adotadora Ana (tinha Rex e Loro)")
    devolvidos = servico.excluir_adotador("529.982.247-25")
    print("Pets que voltaram a ficar disponíveis:")
    for pet in devolvidos:
        print(f"  - #{pet.id} {pet.nome}: status agora é '{pet.status}'")

    titulo("8) Situação final")
    listar(servico)
    print()
    print(texto_estatisticas(servico.estatisticas()))
    print("\nFim da demonstração.")
