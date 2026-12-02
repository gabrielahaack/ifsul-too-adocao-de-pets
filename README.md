# Sistema de Adoção de Pets

Trabalho prático da disciplina **Tecnologia Orientada a Objetos** (Bacharelado em Ciência da Computação).

O sistema simula o controle de um abrigo de animais: cadastra pets (cachorros, gatos e pássaros) e adotadores, lista os pets com filtros e registra adoções. Tudo funciona pelo terminal, com um menu interativo, e os dados ficam apenas em memória.

**Objetivo:** aplicar na prática os 4 pilares da Programação Orientada a Objetos (abstração, encapsulamento, herança e polimorfismo) e três padrões de projeto (**Factory**, **State** e **Singleton**) em um sistema completo em Python, usando só a biblioteca padrão.

---

## 1. Funcionalidades implementadas

| Opção do menu | O que faz |
|---|---|
| 1 - Cadastrar pet | Cadastra um cachorro, gato ou pássaro (criado pela Factory). O id é gerado automaticamente. |
| 2 - Listar pets | Lista todos os pets, com filtro opcional por espécie e/ou por status. |
| 3 - Adotar pet | Vincula um pet disponível a um adotador. O pet passa por Disponível → Em análise → Adotado. |
| 4 - Cadastrar adotador | Cadastra uma pessoa física com CPF, nome, telefone, e-mail, data de nascimento, cidade e UF. |
| 5 - Excluir adotador | Remove o adotador. Se ele tinha pets, eles voltam para **Disponível** e o usuário é avisado. |
| 6 - Listar adotadores | Mostra os adotadores e os pets que cada um adotou. |
| 7 - Sair | Encerra o programa. |

**Regras de negócio e validações**

- 3 espécies: Cachorro (porte), Gato (castrado) e Pássaro (pode falar).
- Idade do pet não pode ser negativa; nome e raça não podem ficar vazios.
- CPF validado pelos dígitos verificadores e **único** no sistema (aceita com ou sem pontuação).
- Telefone com DDD (10 ou 11 dígitos) e e-mail em formato básico (`nome@dominio.ext`).
- Adotador precisa ser **maior de 18 anos**; UF precisa ser uma sigla de estado válida.
- Não é possível adotar um pet que não esteja **Disponível**.
- Erros aparecem como mensagens claras (`[ERRO] ...`), sem stack trace. Entradas inválidas no menu não derrubam o programa.

Extras: carga de dados de exemplo (`--seed`) e uma demonstração automática (`--demo`) para a apresentação.

---

## 2. Estrutura do projeto

```
ifsul-too-adocao-de-pets/
├── main.py                     # ponto de entrada (menu, --seed e --demo)
├── README.md
├── requirements.txt            # sem dependências externas
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── excecoes.py             # exceções do domínio (ErroDominio e filhas)
│   ├── data_seeder.py          # DataSeeder: dados de exemplo
│   ├── models/
│   │   ├── enums.py            # Genero, Porte, StatusPet
│   │   ├── pet.py              # classe abstrata Pet
│   │   ├── cachorro.py
│   │   ├── gato.py
│   │   ├── passaro.py
│   │   └── adotador.py
│   ├── patterns/
│   │   ├── pet_factory.py      # Factory
│   │   ├── pet_state.py        # State
│   │   └── pet_registry.py     # Singleton
│   ├── services/
│   │   └── adocao_service.py   # regras de negócio
│   ├── utils/
│   │   └── validadores.py      # CPF, telefone, e-mail, datas, UF
│   └── cli/
│       ├── menu.py             # menu interativo
│       └── demonstracao.py     # roteiro automático do --demo
└── tests/                      # testes com unittest
    ├── test_validadores.py
    ├── test_factory.py
    ├── test_estados.py
    ├── test_singleton.py
    ├── test_servico.py
    ├── test_polimorfismo.py
    └── test_seeder.py
```

Ajustes em relação à arquitetura sugerida: o projeto fica direto na raiz do repositório (sem a pasta `adocao_pets/`), as exceções ficaram em `src/excecoes.py` (assim todas as camadas usam as mesmas) e a demonstração ficou em `src/cli/demonstracao.py` para não misturar com o menu.

**Separação de responsabilidades:** os modelos não fazem `print` nem `input`; a CLI só lê e mostra dados e chama o `AdocaoService`, que é onde estão as regras.

---

## 3. Descrição das classes

### Modelos (`src/models`)

**`Pet`** (abstrata) — base de todos os animais.
- Atributos: `_id`, `_nome`, `_raca`, `_genero` (`Genero`), `_idade`, `_estado` (objeto `EstadoPet`), `_adotador`.
- Propriedades: `id`, `nome`, `raca`, `genero`, `idade` (com setters que validam), `status` e `adotador` (somente leitura).
- Métodos: `iniciar_analise()`, `adotar(adotador)`, `cancelar_analise()`, `devolver()` (delegam ao estado), `esta_disponivel()`, `definir_id()`.
- Abstratos: `especie`, `emitir_som()`, `cuidados_basicos()`, `descrever()`.

**`Cachorro`**, **`Gato`**, **`Passaro`** — herdam de `Pet`.
- Atributo próprio: `porte` (`Porte`), `castrado` (bool) e `pode_falar` (bool), respectivamente.
- Implementam `emitir_som()` ("Au au", "Miau", "Piu piu"), `cuidados_basicos()` e `descrever()`.

**`Adotador`** — pessoa física.
- Atributos: `_cpf` (só dígitos, sem setter), `_nome`, `_telefone`, `_email`, `_data_nascimento`, `_cidade`, `_uf`.
- Propriedades com validação; `cpf_formatado` e `idade` calculadas.
- Método: `descrever()`.

**Enums** (`enums.py`): `Genero` (Macho/Fêmea), `Porte` (Pequeno/Médio/Grande) e `StatusPet` (Disponível/Em análise/Adotado).

### Padrões (`src/patterns`)

**`PetFactory`** — `criar_pet(especie, dados)` cria o pet certo a partir da espécie e de um dicionário, convertendo e validando os campos.

**`EstadoPet`** (abstrata) e **`Disponivel`**, **`EmAnalise`**, **`Adotado`** — cada estado implementa as transições permitidas (`iniciar_analise`, `adotar`, `cancelar`, `devolver`) e o `nome` do status.

**`PetRegistry`** (Singleton) — guarda pets (`dict` id → pet) e adotadores (`dict` cpf → adotador).
- Métodos: `adicionar_pet`, `buscar_pet`, `listar_pets`, `listar_pets_do_adotador`, `adicionar_adotador`, `buscar_adotador`, `existe_cpf`, `remover_adotador`, `listar_adotadores`, `contar_por_status`, `contar_por_especie`, `total_disponiveis`, `estatisticas`, `resetar`.

### Serviço, dados e interface

**`AdocaoService`** — regras de negócio: `cadastrar_pet`, `listar_pets(especie, status)`, `cadastrar_adotador`, `buscar_adotador`, `excluir_adotador`, `adotar_pet`, `iniciar_analise`, `cancelar_analise`, `desfazer_adocao`, `estatisticas`.

**`DataSeeder`** — `popular()` cadastra 4 adotadores e 6 pets (2 de cada espécie) usando o serviço, e deixa status variados (3 disponíveis, 1 em análise, 2 adotados).

**`Menu`** — laço do menu e um método para cada opção (`_cadastrar_pet`, `_listar_pets`, `_adotar_pet`...).

**Exceções** (`excecoes.py`): `ErroDominio` (base), `DadoInvalidoError`, `EspecieDesconhecidaError`, `TransicaoInvalidaError` e `RegraNegocioError`. A CLI captura `ErroDominio` e mostra só a mensagem.

**`validadores.py`** — funções `validar_cpf`, `validar_telefone`, `validar_email`, `validar_uf`, `converter_data`, `calcular_idade`, `formatar_cpf`.

---

## 4. Pilares da POO

### Abstração

`Pet` é uma classe abstrata: define o que todo pet tem que saber fazer, mas não pode ser instanciada. O mesmo vale para `EstadoPet`.

```python
# src/models/pet.py
class Pet(ABC):
    ...
    @abstractmethod
    def emitir_som(self) -> str:
        pass

    @abstractmethod
    def cuidados_basicos(self) -> str:
        pass

    @abstractmethod
    def descrever(self) -> str:
        pass
```

Tentar fazer `Pet("Genérico", "SRD", Genero.MACHO, 1)` gera `TypeError` (há um teste para isso).

### Encapsulamento

Os atributos ficam "protegidos" (`_nome`, `_idade`...) e o acesso é feito por `@property`. Os setters validam antes de guardar. O `status` **não tem setter**: só muda pelas transições do State. O CPF também não tem setter.

```python
# src/models/pet.py
@property
def idade(self) -> int:
    return self._idade

@idade.setter
def idade(self, valor: int):
    if not isinstance(valor, int) or isinstance(valor, bool):
        raise DadoInvalidoError("A idade do pet deve ser um número inteiro.")
    if valor < 0:
        raise DadoInvalidoError("A idade do pet não pode ser negativa.")
    self._idade = valor

@property
def status(self) -> str:
    # O status não tem setter: ele só muda pelas transições do State
    return self._estado.nome
```

### Herança

`Cachorro`, `Gato` e `Passaro` herdam de `Pet` e reaproveitam o construtor com `super()`. Os estados herdam de `EstadoPet` e reaproveitam o comportamento padrão (transição inválida).

```python
# src/models/cachorro.py
class Cachorro(Pet):
    def __init__(self, nome: str, raca: str, genero: Genero, idade: int, porte: Porte):
        super().__init__(nome, raca, genero, idade)
        self.porte = porte
```

### Polimorfismo

A lista de pets é percorrida do mesmo jeito, e cada objeto responde com o seu próprio comportamento:

```python
# src/cli/demonstracao.py
for pet in servico.listar_pets():
    print(f"{pet.nome} ({pet.especie}): {pet.emitir_som()}")
```

Saída: `Rex (Cachorro): Au au`, `Mimi (Gato): Miau`, `Piu (Pássaro): Piu piu`...

Também há polimorfismo nos estados: a mesma chamada `pet.adotar(adotador)` funciona em `EmAnalise`, mas lança `TransicaoInvalidaError` em `Disponivel` e `Adotado`.

---

## 5. Padrões de projeto

### Factory — `src/patterns/pet_factory.py`

**O que é:** um padrão de criação em que uma classe fica responsável por decidir qual objeto instanciar.

**Por que foi usado:** a CLI e o DataSeeder só sabem a espécie (um texto) e os dados digitados. A Factory escolhe entre `Cachorro`, `Gato` e `Passaro`, converte os textos (ex.: `"g"` → `Porte.GRANDE`, `"s"` → `True`) e valida os campos de cada espécie. Assim ninguém mais precisa de `if especie == ...` espalhado pelo código, e uma nova espécie só mexe neste arquivo.

**Onde está:**

```python
pet = PetFactory.criar_pet("cachorro", {
    "nome": "Rex", "raca": "Vira-lata", "genero": "M", "idade": 3, "porte": "M"})
```

Espécie desconhecida lança `EspecieDesconhecidaError`. O `AdocaoService.cadastrar_pet` (usado pela CLI e pelo DataSeeder) cria pets somente por ela.

### State — `src/patterns/pet_state.py`

**O que é:** um padrão comportamental em que o objeto muda de comportamento conforme o seu estado interno, delegando as ações para um objeto que representa esse estado.

**Por que foi usado:** o pet tem regras diferentes em cada status (não dá para adotar um pet já adotado, não dá para devolver um pet disponível...). Em vez de vários `if status == ...`, cada estado é uma classe que sabe quais transições pode fazer. Transições não permitidas lançam `TransicaoInvalidaError`.

**Diagrama de estados:**

```
                 iniciar_analise()              adotar(adotador)
  +------------+ -----------------> +------------+ ----------------> +---------+
  | Disponível |                    | Em análise |                   | Adotado |
  +------------+ <----------------- +------------+                   +---------+
        ^             cancelar()                                          |
        |                                                                 |
        +-----------------------------------------------------------------+
                  devolver()  (adotador excluído ou adoção desfeita)
```

**Onde está:** o `Pet` guarda o estado atual e delega:

```python
# src/models/pet.py
def adotar(self, adotador):
    self._estado.adotar(self, adotador)

# src/patterns/pet_state.py
class EmAnalise(EstadoPet):
    def adotar(self, pet, adotador):
        ...
        pet._mudar_estado(Adotado(), adotador)
```

No `AdocaoService.adotar_pet`, a opção "Adotar pet" passa por todos os estados em uma única ação do usuário:

```python
pet.iniciar_analise()   # Disponível -> Em análise
pet.adotar(adotador)    # Em análise -> Adotado
```

### Singleton — `src/patterns/pet_registry.py`

**O que é:** um padrão de criação que garante que uma classe tenha só uma instância e oferece um ponto de acesso global a ela.

**Por que foi usado:** os dados ficam só em memória, então o serviço, a CLI, o DataSeeder e os testes precisam enxergar as **mesmas** listas de pets e adotadores. Com o Singleton, qualquer `PetRegistry()` devolve o mesmo objeto.

**Onde está:**

```python
class PetRegistry:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia._inicializar()
        return cls._instancia
```

O método `resetar()` limpa os dados e é usado no `setUp` dos testes para que um teste não interfira no outro.

**Possíveis evoluções (não implementadas):** um **Observer** poderia avisar o adotador quando um pet novo fosse cadastrado, e um **Strategy** poderia permitir diferentes critérios de análise de adoção.

---

## 6. Como executar

**Requisitos:** Python 3.10 ou superior (testado com Python 3.14). Não há dependências externas.

Na pasta do projeto:

```powershell
python main.py
```

Abre o menu e pergunta se deseja carregar os dados de exemplo.

```powershell
python main.py --seed
```

Abre o menu já com os dados de exemplo carregados (6 pets e 4 adotadores).

```powershell
python main.py --demo
```

Roda uma demonstração automática, sem interação: carga de dados, listagem, sons dos pets, filtros, adoção válida, tentativas inválidas (pet já adotado, transição inválida, CPF inválido, menor de idade, espécie desconhecida, idade negativa), exclusão de adotador devolvendo pets e estatísticas finais.

CPFs válidos dos dados de exemplo, para testar no menu: `529.982.247-25` (Ana, com 2 pets), `111.444.777-35`, `390.533.447-05` e `853.513.468-93`. Outro CPF válido livre para cadastro: `714.602.380-01`.

---

## 7. Como testar

```powershell
python -m unittest discover -s tests -v
```

São 50 testes com `unittest` (biblioteca padrão), cobrindo:

- **Validadores:** CPF válido e inválido, telefone, e-mail, datas e cálculo de idade.
- **Factory:** criação de cada espécie, espécie inválida, campos inválidos e `Pet` abstrata.
- **State:** transições válidas e inválidas, e o `status` sem setter.
- **Singleton:** mesma instância, dados compartilhados, ids sequenciais e `resetar()`.
- **Serviço:** cadastro, CPF duplicado, menor de idade, adoção, pet indisponível, exclusão devolvendo pets.
- **Polimorfismo:** `emitir_som()`, `descrever()` e `cuidados_basicos()`.
- **DataSeeder:** quantidades, espécies e status variados.

---

## 8. Detalhamento de Aprendizado

### Dificuldades encontradas

Entender como o State delega as ações, por que o Singleton usa `__new__`, a conta dos dígitos do CPF e como integrar o sistema ao Git.

### Como resolvi

Busquei ajuda em vídeos explicativos e material externo sobre os padrões e assuntos relacionados as minhas dificuldades.

### Principal aprendizado

Aprendi a implementar os concêitos de orientação a objetos em uma aplicação real. 

---

## 9. Declaração de Uso de IA

### Ferramenta e modelo utilizados

Foi utilizado o **Claude Code**, ferramenta da Anthropic, com o modelo **Claude Opus 5.5**.

### Em quais partes do trabalho a IA foi utilizada

- Auxilio na estruturação do projeto, servindo como um análista de sistema, delegando tarefas e passos ordenados para a criação da aplicação.

- Ajudou na integração do sistema ao Git e configuração do projeto na minha maquina local.

- Apoio no desenvolvimento do README, para uma descrição detalhada da aplicação.

### Aprendizado com o uso

- Breve entendimento sobre o funcionamento do Git.

- Contexto mais amplo de como um sistema é estruturado.
