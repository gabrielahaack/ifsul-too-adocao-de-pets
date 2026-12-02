"""Ponto de entrada do Sistema de Adoção de Pets.

Uso:
    python main.py          -> abre o menu (pergunta se quer carregar exemplos)
    python main.py --seed   -> abre o menu já com os dados de exemplo
    python main.py --demo   -> roda a demonstração automática
"""

import sys

from src.cli.demonstracao import executar_demonstracao
from src.cli.menu import Menu
from src.data_seeder import DataSeeder
from src.services.adocao_service import AdocaoService


def main():
    argumentos = sys.argv[1:]

    if "--demo" in argumentos:
        executar_demonstracao()
        return

    servico = AdocaoService()
    menu = Menu(servico)

    try:
        if "--seed" in argumentos:
            carregar = True
        else:
            resposta = input("Deseja carregar os dados de exemplo? (s/n): ").strip().lower()
            carregar = resposta == "s" or resposta == "sim"

        if carregar:
            DataSeeder(servico).popular()
            print("\nDados de exemplo carregados:")
            menu.mostrar_estatisticas()

        menu.executar()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C ou fim da entrada: encerra sem mostrar stack trace
        print("\n\nPrograma encerrado.")


if __name__ == "__main__":
    main()
