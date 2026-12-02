from src.excecoes import DadoInvalidoError, ErroDominio
from src.models.enums import StatusPet

ESPECIES_MENU = {"1": "Cachorro", "2": "Gato", "3": "Pássaro"}
ESPECIES_FACTORY = {"1": "cachorro", "2": "gato", "3": "passaro"}
STATUS_MENU = {
    "1": StatusPet.DISPONIVEL.value,
    "2": StatusPet.EM_ANALISE.value,
    "3": StatusPet.ADOTADO.value,
}


def texto_estatisticas(dados: dict) -> str:
    linhas = [
        f"Pets cadastrados: {dados['total_pets']} | Adotadores: {dados['total_adotadores']}",
    ]
    partes_status = []
    for status, quantidade in dados["por_status"].items():
        partes_status.append(f"{status}: {quantidade}")
    linhas.append("Por status -> " + " | ".join(partes_status))

    partes_especie = []
    for especie, quantidade in dados["por_especie"].items():
        partes_especie.append(f"{especie}: {quantidade}")
    linhas.append("Por espécie -> " + " | ".join(partes_especie))
    return "\n".join(linhas)


class Menu:
    """Menu interativo no terminal.

    A CLI só faz entrada e saída (input/print). As regras ficam no
    AdocaoService, que é chamado aqui.
    """

    def __init__(self, servico):
        self._servico = servico

    def executar(self):
        while True:
            self._mostrar_opcoes()
            opcao = self._ler("Escolha uma opção: ")

            if opcao == "7":
                print("\nObrigado por usar o sistema. Até logo!")
                break

            # Qualquer erro de regra vira só uma mensagem; o programa continua
            try:
                if opcao == "1":
                    self._cadastrar_pet()
                elif opcao == "2":
                    self._listar_pets()
                elif opcao == "3":
                    self._adotar_pet()
                elif opcao == "4":
                    self._cadastrar_adotador()
                elif opcao == "5":
                    self._excluir_adotador()
                elif opcao == "6":
                    self._listar_adotadores()
                else:
                    print("\nOpção inválida. Digite um número de 1 a 7.")
            except ErroDominio as erro:
                print(f"\n[ERRO] {erro}")
            except Exception:
                print("\n[ERRO] Ocorreu um erro inesperado. Tente novamente.")

    def mostrar_estatisticas(self):
        print(texto_estatisticas(self._servico.estatisticas()))

    # ---------- auxiliares de entrada ----------

    def _ler(self, mensagem: str) -> str:
        return input(mensagem).strip()

    def _ler_id(self, mensagem: str) -> int:
        texto = self._ler(mensagem)
        try:
            return int(texto)
        except ValueError:
            raise DadoInvalidoError("O id deve ser um número inteiro.")

    def _confirmar(self, mensagem: str) -> bool:
        resposta = self._ler(mensagem + " (s/n): ").lower()
        return resposta == "s" or resposta == "sim"

    def _mostrar_opcoes(self):
        print("\n========== ADOÇÃO DE PETS ==========")
        print("1 - Cadastrar pet")
        print("2 - Listar pets")
        print("3 - Adotar pet")
        print("4 - Cadastrar adotador")
        print("5 - Excluir adotador")
        print("6 - Listar adotadores")
        print("7 - Sair")
        print("====================================")

    def _imprimir_pets(self, pets: list):
        if len(pets) == 0:
            print("Nenhum pet encontrado.")
            return
        for pet in pets:
            print(pet.descrever())
            if pet.adotador is not None:
                print(f"    Adotado por: {pet.adotador.nome}")

    def _imprimir_adotadores(self, adotadores: list):
        if len(adotadores) == 0:
            print("Nenhum adotador cadastrado.")
            return
        for adotador in adotadores:
            print(adotador.descrever())

    # ---------- opções do menu ----------

    def _cadastrar_pet(self):
        print("\n--- Cadastrar pet ---")
        print("Espécie: 1) Cachorro  2) Gato  3) Pássaro")
        opcao = self._ler("Escolha a espécie: ")
        if opcao not in ESPECIES_FACTORY:
            raise DadoInvalidoError("Espécie inválida. Escolha 1, 2 ou 3.")
        especie = ESPECIES_FACTORY[opcao]

        dados = {
            "nome": self._ler("Nome: "),
            "raca": self._ler("Raça: "),
            "genero": self._ler("Gênero (M/F): "),
            "idade": self._ler("Idade (anos): "),
        }
        if especie == "cachorro":
            dados["porte"] = self._ler("Porte (P/M/G): ")
        elif especie == "gato":
            dados["castrado"] = self._ler("É castrado? (s/n): ")
        else:
            dados["pode_falar"] = self._ler("Pode falar? (s/n): ")

        pet = self._servico.cadastrar_pet(especie, dados)
        print(f"\nPet cadastrado com sucesso! Id: {pet.id}")
        print(pet.descrever())

    def _listar_pets(self):
        print("\n--- Listar pets ---")
        opcao = self._ler("Filtrar por espécie - 1) Cachorro 2) Gato 3) Pássaro [Enter = todas]: ")
        especie = None
        if opcao != "":
            if opcao not in ESPECIES_MENU:
                raise DadoInvalidoError("Filtro de espécie inválido.")
            especie = ESPECIES_MENU[opcao]

        opcao = self._ler("Filtrar por status - 1) Disponível 2) Em análise 3) Adotado [Enter = todos]: ")
        status = None
        if opcao != "":
            if opcao not in STATUS_MENU:
                raise DadoInvalidoError("Filtro de status inválido.")
            status = STATUS_MENU[opcao]

        pets = self._servico.listar_pets(especie, status)
        print()
        self._imprimir_pets(pets)
        print(f"\nTotal listado: {len(pets)}")

    def _adotar_pet(self):
        print("\n--- Adotar pet ---")
        disponiveis = self._servico.listar_pets(status=StatusPet.DISPONIVEL.value)
        if len(disponiveis) == 0:
            print("Não há pets disponíveis para adoção no momento.")
            return
        adotadores = self._servico.listar_adotadores()
        if len(adotadores) == 0:
            print("Cadastre um adotador antes de fazer uma adoção.")
            return

        print("Pets disponíveis:")
        self._imprimir_pets(disponiveis)
        print("\nAdotadores:")
        self._imprimir_adotadores(adotadores)

        id_pet = self._ler_id("\nId do pet: ")
        cpf = self._ler("CPF do adotador: ")
        pet = self._servico.adotar_pet(id_pet, cpf)
        print(f"\nAdoção concluída! {pet.nome} agora é de {pet.adotador.nome}.")
        print(f"Dica de cuidados: {pet.cuidados_basicos()}")

    def _cadastrar_adotador(self):
        print("\n--- Cadastrar adotador ---")
        cpf = self._ler("CPF: ")
        nome = self._ler("Nome: ")
        telefone = self._ler("Telefone (ex.: (53) 99999-1234): ")
        email = self._ler("E-mail: ")
        data_nascimento = self._ler("Data de nascimento (dd/mm/aaaa): ")
        cidade = self._ler("Cidade: ")
        uf = self._ler("UF: ")

        adotador = self._servico.cadastrar_adotador(
            cpf, nome, telefone, email, data_nascimento, cidade, uf)
        print("\nAdotador cadastrado com sucesso!")
        print(adotador.descrever())

    def _excluir_adotador(self):
        print("\n--- Excluir adotador ---")
        adotadores = self._servico.listar_adotadores()
        if len(adotadores) == 0:
            print("Nenhum adotador cadastrado.")
            return
        self._imprimir_adotadores(adotadores)

        cpf = self._ler("\nCPF do adotador a excluir: ")
        adotador = self._servico.buscar_adotador(cpf)
        pets = self._servico.listar_pets_do_adotador(cpf)
        if len(pets) > 0:
            print(f"Atenção: {adotador.nome} possui {len(pets)} pet(s) adotado(s).")
        if not self._confirmar(f"Confirma a exclusão de {adotador.nome}?"):
            print("Exclusão cancelada.")
            return

        devolvidos = self._servico.excluir_adotador(cpf)
        print(f"\nAdotador {adotador.nome} excluído.")
        if len(devolvidos) > 0:
            print("Os seguintes pets voltaram a ficar Disponíveis:")
            for pet in devolvidos:
                print(f"  - #{pet.id} {pet.nome} ({pet.especie})")

    def _listar_adotadores(self):
        print("\n--- Adotadores cadastrados ---")
        adotadores = self._servico.listar_adotadores()
        self._imprimir_adotadores(adotadores)
        for adotador in adotadores:
            pets = self._servico.listar_pets_do_adotador(adotador.cpf)
            if len(pets) > 0:
                nomes = []
                for pet in pets:
                    nomes.append(pet.nome)
                print(f"    {adotador.nome} adotou: {', '.join(nomes)}")
