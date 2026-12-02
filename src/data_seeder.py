class DataSeeder:
    """Popula o sistema com dados de exemplo para demonstração e testes.

    Usa o serviço (que por sua vez usa a Factory), então os dados passam
    pelas mesmas validações e regras de quando o usuário cadastra pela CLI.
    """

    def __init__(self, servico):
        self._servico = servico

    def popular(self):
        self._cadastrar_adotadores()
        self._cadastrar_pets()
        self._registrar_adocoes()

    def _cadastrar_adotadores(self):
        self._servico.cadastrar_adotador(
            "529.982.247-25", "Ana Souza", "(53) 99911-2233",
            "ana.souza@email.com", "15/03/1990", "Pelotas", "RS")
        self._servico.cadastrar_adotador(
            "111.444.777-35", "Bruno Lima", "(51) 98877-6655",
            "bruno.lima@email.com", "02/11/1985", "Porto Alegre", "RS")
        self._servico.cadastrar_adotador(
            "390.533.447-05", "Carla Mendes", "(48) 3222-1100",
            "carla.mendes@email.com", "28/07/2000", "Florianópolis", "SC")
        self._servico.cadastrar_adotador(
            "853.513.468-93", "Diego Rocha", "(41) 99700-4455",
            "diego.rocha@email.com", "10/01/1978", "Curitiba", "PR")

    def _cadastrar_pets(self):
        # 2 pets de cada espécie, todos criados pela Factory (via serviço)
        self._servico.cadastrar_pet("cachorro", {
            "nome": "Rex", "raca": "Vira-lata", "genero": "M", "idade": 3, "porte": "M"})
        self._servico.cadastrar_pet("cachorro", {
            "nome": "Luna", "raca": "Labrador", "genero": "F", "idade": 5, "porte": "G"})
        self._servico.cadastrar_pet("gato", {
            "nome": "Mimi", "raca": "Siamês", "genero": "F", "idade": 2, "castrado": True})
        self._servico.cadastrar_pet("gato", {
            "nome": "Tom", "raca": "SRD", "genero": "M", "idade": 1, "castrado": False})
        self._servico.cadastrar_pet("passaro", {
            "nome": "Loro", "raca": "Papagaio", "genero": "M", "idade": 10, "pode_falar": True})
        self._servico.cadastrar_pet("passaro", {
            "nome": "Piu", "raca": "Calopsita", "genero": "F", "idade": 1, "pode_falar": False})

    def _registrar_adocoes(self):
        # Deixa os status variados: 2 adotados, 1 em análise e 3 disponíveis
        self._servico.adotar_pet(1, "529.982.247-25")   # Rex -> Ana
        self._servico.adotar_pet(5, "529.982.247-25")   # Loro -> Ana
        self._servico.iniciar_analise(4)                # Tom fica em análise
