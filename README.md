# Caminho Hamiltoniano em Python

## 📋 Descrição do Projeto

Este projeto implementa um algoritmo para encontrar **Caminho Hamiltoniano** em grafos orientados e não-orientados utilizando a técnica de **Backtracking**. Um Caminho Hamiltoniano é um caminho que visita cada vértice do grafo exatamente uma vez, sendo um problema clássico da teoria dos grafos e relacionado ao famoso Problema do Caixeiro Viajante.

### O que é um Caminho Hamiltoniano?

Um Caminho Hamiltoniano em um grafo G = (V, E) é uma sequência de vértices v₁, v₂, ..., vₙ onde:

- Cada vértice aparece exatamente uma vez
- Existe uma aresta entre vértices consecutivos no caminho
- O caminho não precisa retornar ao vértice inicial (diferente do Ciclo Hamiltoniano)

---

## 🎯 Funcionalidades

- ✅ Suporte para grafos orientados e não-orientados
- ✅ Implementação com algoritmo de Backtracking
- ✅ Busca automática começando de todos os vértices possíveis
- ✅ Representação do grafo usando Lista de Adjacências
- ✅ 4 exemplos pré-configurados para demonstração
- ✅ Modo interativo para criar grafos personalizados
- ✅ **[PONTO EXTRA]** Visualização gráfica com NetworkX e Matplotlib
- ✅ **[PONTO EXTRA]** Exportação de imagens em alta resolução (PNG)

---

## 📁 Estrutura do Projeto

```
.
├── main.py                 # Algoritmo principal de Caminho Hamiltoniano
├── view.py                 # Módulo de visualização gráfica (Ponto Extra)
├── requirements.txt        # Dependências do projeto
├── README.md              # Documentação completa
└── assets/                # Imagens geradas pela visualização
    ├── exemplo1_grafo_original.png
    ├── exemplo1_caminho.png
    ├── exemplo2_grafo_original.png
    ├── exemplo2_caminho.png
    ├── exemplo3_grafo_original.png
    └── exemplo3_caminho.png
```

---

## 🚀 Como Executar o Projeto

### Pré-requisitos

- Python 3.6 ou superior instalado
- Nenhuma biblioteca externa necessária (usa apenas biblioteca padrão)

### Passos para Execução

1. **Clone o repositório:**

```bash
git clone https://github.com/luizpsg/trabalho_individual_3_FPAA
cd trabalho_individual_3_FPAA
```

2. **Execute o programa principal:**

```bash
python main.py
```

3. **Interaja com o programa:**
   - O programa executará 4 exemplos automaticamente
   - Ao final, você pode criar seu próprio grafo no modo interativo

### Executando a Visualização Gráfica (Ponto Extra)

Para utilizar a funcionalidade de visualização gráfica:

1. **Instale as dependências:**

```bash
pip install -r requirements.txt
```

Ou instale manualmente:

```bash
pip install networkx matplotlib
```

2. **Execute o módulo de visualização:**

```bash
python view.py
```

3. **Opções do menu de visualização:**
   - Exemplo 1: Grafo não-orientado com 5 vértices
   - Exemplo 2: Grafo orientado com 4 vértices
   - Exemplo 3: Grafo completo K6
   - Criar grafo personalizado e visualizar

**Nota:** As imagens geradas são salvas automaticamente na pasta `assets/`

### Exemplo de Execução

```
============================================================
ALGORITMO PARA CAMINHO HAMILTONIANO
Trabalho Individual 3 - FPAA
============================================================

============================================================
EXEMPLO 1: Grafo Não-Orientado com 5 vértices
============================================================

Representação do Grafo (Lista de Adjacências):
Vértice 0: [1, 4]
Vértice 1: [0, 2, 4]
Vértice 2: [1, 3]
Vértice 3: [2, 4]
Vértice 4: [3, 0, 1]

Buscando Caminho Hamiltoniano...
✓ Caminho Hamiltoniano encontrado: [0, 1, 2, 3, 4]
```

---

## 🎨 Visualização Gráfica (Ponto Extra)

O projeto inclui um módulo adicional `view.py` que permite visualizar os grafos e destacar o Caminho Hamiltoniano encontrado usando as bibliotecas **NetworkX** e **Matplotlib**.

### Funcionalidades de Visualização

- ✅ Desenha o grafo original com todos os vértices e arestas
- ✅ Destaca o Caminho Hamiltoniano em vermelho
- ✅ Diferencia vértice inicial (verde), final (vermelho) e intermediários (amarelo)
- ✅ Mostra a ordem de visitação dos vértices
- ✅ Suporta grafos orientados e não-orientados
- ✅ Salva imagens em alta resolução (300 DPI)
- ✅ Legenda explicativa em cada visualização

### Exemplo de Visualização 1: Grafo Não-Orientado

**Grafo Original:**

![Exemplo 1 - Grafo Original](assets/exemplo1_grafo_original.png)

**Caminho Hamiltoniano Destacado:**

![Exemplo 1 - Caminho Hamiltoniano](assets/exemplo1_caminho.png)

O caminho encontrado foi: **0 → 1 → 2 → 3 → 4**

### Exemplo de Visualização 2: Grafo Orientado

**Grafo Original:**

![Exemplo 2 - Grafo Original](assets/exemplo2_grafo_original.png)

**Caminho Hamiltoniano Destacado:**

![Exemplo 2 - Caminho Hamiltoniano](assets/exemplo2_caminho.png)

O caminho encontrado foi: **0 → 1 → 2 → 3**

### Exemplo de Visualização 3: Grafo Completo K6

**Grafo Original:**

![Exemploe 3 - Grafo Original](assets/exemplo3_grafo_original.png)

**Caminho Hamiltoniano Destacado:**

![Exemplo 3 - Caminho Hamiltoniano](assets/exemplo3_caminho.png)

### Como Usar a Visualização

```python
from main import GrafoHamiltoniano
from view import VisualizadorGrafo

# Criar um grafo
g = GrafoHamiltoniano(5, orientado=False)
g.adicionar_aresta(0, 1)
g.adicionar_aresta(1, 2)
# ... adicionar mais arestas

# Encontrar caminho
caminho = g.buscar_todos_caminhos()

# Visualizar
viz = VisualizadorGrafo(g)
viz.visualizar_completo(caminho, salvar_imagens=True)
```

---

## 💻 Explicação do Algoritmo (Linha a Linha)

### Estrutura Principal: Classe `GrafoHamiltoniano`

#### 1. Inicialização do Grafo (`__init__`)

```python
def __init__(self, num_vertices, orientado=False):
    self.num_vertices = num_vertices
    self.orientado = orientado
    self.grafo = [[] for _ in range(num_vertices)]
```

- **Linha 1:** Define o construtor da classe
- **Linha 2:** Armazena o número de vértices do grafo
- **Linha 3:** Define se o grafo é orientado (True) ou não-orientado (False)
- **Linha 4:** Cria uma lista de adjacências vazia para cada vértice

#### 2. Adicionar Arestas (`adicionar_aresta`)

```python
def adicionar_aresta(self, u, v):
    self.grafo[u].append(v)
    if not self.orientado:
        self.grafo[v].append(u)
```

- **Linha 2:** Adiciona v à lista de adjacências de u (aresta u → v)
- **Linha 3-4:** Se o grafo não é orientado, adiciona a aresta reversa (v → u)

#### 3. Verificação de Segurança (`eh_seguro`)

```python
def eh_seguro(self, v, pos, caminho):
    if v not in self.grafo[caminho[pos - 1]]:
        return False

    if v in caminho:
        return False

    return True
```

- **Linha 2-3:** Verifica se existe aresta do último vértice do caminho atual para v
- **Linha 5-6:** Verifica se o vértice v já está no caminho (evita repetição)
- **Linha 8:** Retorna True se ambas condições são satisfeitas

#### 4. Backtracking Recursivo (`backtracking_hamiltoniano`)

```python
def backtracking_hamiltoniano(self, caminho, pos):
    # Caso base: todos os vértices foram visitados
    if pos == self.num_vertices:
        return True

    # Tenta adicionar cada vértice ao caminho
    for v in range(self.num_vertices):
        if self.eh_seguro(v, pos, caminho):
            caminho[pos] = v

            # Chamada recursiva para construir o resto do caminho
            if self.backtracking_hamiltoniano(caminho, pos + 1):
                return True

            # Backtrack: remove o vértice se não levou a solução
            caminho[pos] = -1

    return False
```

**Explicação detalhada:**

- **Linha 2-4:** **Caso base** - Se todos os vértices foram incluídos (pos == num_vertices), encontramos um caminho válido
- **Linha 7:** Itera sobre todos os vértices possíveis
- **Linha 8:** Verifica se é seguro adicionar o vértice v na posição atual
- **Linha 9:** Adiciona o vértice v ao caminho
- **Linha 12-13:** **Recursão** - Tenta construir o restante do caminho
- **Linha 16:** **Backtracking** - Se a recursão falhou, remove v do caminho (desfaz a escolha)
- **Linha 18:** Retorna False se nenhum vértice levou a uma solução

#### 5. Encontrar Caminho (`encontrar_caminho_hamiltoniano`)

```python
def encontrar_caminho_hamiltoniano(self, vertice_inicial=0):
    caminho = [-1] * self.num_vertices
    caminho[0] = vertice_inicial

    if self.backtracking_hamiltoniano(caminho, 1):
        return caminho
    else:
        return None
```

- **Linha 2:** Inicializa o caminho com -1 (vazio)
- **Linha 3:** Define o vértice inicial do caminho
- **Linha 5-8:** Chama o backtracking e retorna o caminho ou None

#### 6. Buscar Todos os Caminhos (`buscar_todos_caminhos`)

```python
def buscar_todos_caminhos(self):
    for vertice in range(self.num_vertices):
        caminho = self.encontrar_caminho_hamiltoniano(vertice)
        if caminho:
            return caminho
    return None
```

- **Linha 2-5:** Tenta encontrar caminho começando de cada vértice
- **Linha 6:** Retorna None se nenhum caminho foi encontrado

### Lógica do Algoritmo de Backtracking

O algoritmo funciona da seguinte forma:

1. **Inicialização:** Começa com um vértice inicial no caminho
2. **Exploração:** Para cada posição, tenta adicionar um vértice ainda não visitado
3. **Verificação:** Antes de adicionar, verifica se existe aresta e se não está repetido
4. **Recursão:** Se válido, avança para a próxima posição
5. **Backtracking:** Se chegou a um beco sem saída, volta e tenta outro vértice
6. **Sucesso:** Quando todos os vértices foram visitados, retorna o caminho
7. **Falha:** Se esgotou todas as possibilidades sem sucesso, retorna None

---

## 📊 Relatório Técnico

### 1. Classes de Complexidade Computacional

#### 1.1 Classificação do Problema do Caminho Hamiltoniano

O problema do **Caminho Hamiltoniano** pertence à classe **NP-Completo**.

**Explicação das Classes:**

- **Classe P:** Problemas que podem ser resolvidos em tempo polinomial (ex: ordenação, busca binária)
- **Classe NP:** Problemas cuja solução pode ser verificada em tempo polinomial
- **Classe NP-Completo:** Problemas que são NP e tão difíceis quanto qualquer outro problema em NP
- **Classe NP-Difícil:** Problemas pelo menos tão difíceis quanto os NP-Completos, mas não necessariamente em NP

#### 1.2 Por que o Caminho Hamiltoniano é NP-Completo?

**Argumentos:**

1. **Pertence a NP:** Dada uma sequência de vértices, é possível verificar em tempo polinomial O(V) se ela forma um Caminho Hamiltoniano válido:

   - Verificar se cada vértice aparece exatamente uma vez: O(V)
   - Verificar se existe aresta entre vértices consecutivos: O(V)

2. **É NP-Difícil:** Foi demonstrado através de redução que o problema SAT (satisfatibilidade booleana) pode ser reduzido ao Caminho Hamiltoniano em tempo polinomial

3. **Relação com o Problema do Caixeiro Viajante:**
   - O Problema do Caixeiro Viajante (TSP) é NP-Completo
   - TSP pode ser reduzido ao problema do Ciclo Hamiltoniano
   - Caminho Hamiltoniano é uma generalização do Ciclo Hamiltoniano
   - Portanto, Caminho Hamiltoniano também é NP-Completo

**Características que confirmam NP-Completude:**

- Não existe algoritmo conhecido que resolva o problema em tempo polinomial
- A busca exaustiva é necessária (backtracking explora o espaço de soluções)
- Pequenas mudanças no grafo podem mudar drasticamente a solução

#### 1.3 Implicações Práticas

Como o problema é NP-Completo:

- Para grafos grandes, o tempo de execução cresce exponencialmente
- Algoritmos exatos são impraticáveis para n > 20 vértices
- Em aplicações reais, usa-se heurísticas e aproximações

---

### 2. Análise da Complexidade Assintótica de Tempo

#### 2.1 Complexidade do Algoritmo Implementado

**Complexidade de Tempo:** **O(n! × n)** onde n é o número de vértices

#### 2.2 Método de Determinação da Complexidade

**Método utilizado:** Contagem de operações e análise da árvore de recursão

**Análise detalhada:**

1. **Profundidade da recursão:** n níveis (um para cada vértice)

2. **Ramificação em cada nível:**

   - No nível 1: até n possibilidades
   - No nível 2: até (n-1) possibilidades
   - No nível 3: até (n-2) possibilidades
   - ...
   - No nível n: 1 possibilidade

3. **Total de caminhos explorados:** n × (n-1) × (n-2) × ... × 1 = **n!**

4. **Trabalho em cada nó:**

   - `eh_seguro()`: O(n) - verifica se vértice está no caminho
   - Outras operações: O(1)

5. **Complexidade total:** n! × n = **O(n! × n)**

**Simplificação:** Geralmente expressa-se como **O(n!)** pois o fator n é dominado pelo fatorial

#### 2.3 Expansão da Complexidade

Para entender o crescimento:

- n = 5: 5! = 120 operações
- n = 10: 10! = 3.628.800 operações
- n = 15: 15! ≈ 1.3 trilhões de operações
- n = 20: 20! ≈ 2.4 × 10¹⁸ operações

**Complexidade Espacial:** O(n) - para armazenar o caminho e a pilha de recursão

---

### 3. Aplicação do Teorema Mestre

#### 3.1 Pode-se Aplicar o Teorema Mestre?

**Resposta: NÃO**

#### 3.2 Justificativa

O **Teorema Mestre** é aplicável apenas a recorrências da forma:

```
T(n) = a × T(n/b) + f(n)
```

Onde:

- **a ≥ 1:** número de subproblemas
- **b > 1:** fator de divisão do problema
- **f(n):** custo de dividir e combinar

**Critérios de aplicabilidade:**

1. A recorrência deve ter subproblemas de tamanho igual (n/b)
2. O número de subproblemas deve ser constante (a)
3. Todos os subproblemas devem ser do mesmo tamanho

#### 3.3 Por que NÃO se aplica ao nosso algoritmo?

O algoritmo de backtracking para Caminho Hamiltoniano:

1. **Não divide o problema:** Não há divisão em subproblemas de tamanho n/b
2. **Número variável de ramificações:** Em cada nível, o número de chamadas recursivas varia (de n até 1)
3. **Estrutura de árvore não-uniforme:** A árvore de recursão não é balanceada
4. **Recorrência não-padrão:** A recorrência é:
   ```
   T(n) = n × T(n-1) + O(n)
   ```
   Que resulta em O(n!), não se enquadrando na forma do Teorema Mestre

**Métodos adequados para análise:**

- Análise da árvore de recursão
- Contagem direta de operações
- Análise combinatória

---

### 4. Análise dos Casos de Complexidade

#### 4.1 Melhor Caso: O(n²)

**Cenário:** O caminho é encontrado na primeira tentativa

**Exemplo:**

- Grafo linear: 0 → 1 → 2 → 3 → 4
- Começando do vértice 0, o algoritmo encontra o caminho sem backtracking

**Análise:**

- Cada vértice é adicionado diretamente: n iterações
- Cada iteração verifica O(n) vértices
- Total: **O(n²)**

**Características do melhor caso:**

- Grafo possui estrutura linear ou quase linear
- Caminho existe começando do primeiro vértice testado
- Poucas (ou nenhuma) operações de backtracking

#### 4.2 Caso Médio: O(n!)

**Cenário:** Situação típica em grafos aleatórios

**Análise:**

- Necessita explorar uma fração significativa do espaço de busca
- Algumas podas acontecem, mas não suficientes
- Ordem de complexidade permanece fatorial

**Características do caso médio:**

- Grafo possui conectividade moderada
- Algumas decisões erradas levam a backtracking
- Explora parcialmente a árvore de possibilidades

#### 4.3 Pior Caso: O(n! × n)

**Cenário:** Todas as possibilidades precisam ser exploradas

**Exemplos:**

1. **Grafo completo:** Todos os vértices conectados a todos
2. **Grafo sem caminho:** Força exploração completa antes de concluir inexistência

**Análise:**

- Algoritmo explora toda a árvore de recursão
- Cada um dos n! caminhos é testado
- Verificações de segurança: O(n) por nó
- Total: **O(n! × n)**

**Características do pior caso:**

- Alta conectividade (muitas arestas)
- Caminho não existe ou está muito "escondido"
- Máximo número de operações de backtracking

#### 4.4 Impacto no Desempenho

**Diferenças práticas entre os casos:**

| Vértices | Melhor Caso | Caso Médio | Pior Caso |
| -------- | ----------- | ---------- | --------- |
| 5        | ~25 ops     | ~100 ops   | ~600 ops  |
| 10       | ~100 ops    | ~106 ops   | ~107 ops  |
| 15       | ~225 ops    | ~1011 ops  | ~1013 ops |

**Gráfico de crescimento:**

```
Operações
    │
10¹⁸│                                    ╱ Pior Caso
    │                                 ╱
10¹²│                            ╱
    │                       ╱
10⁶ │              ╱    ╱ Caso Médio
    │         ╱────
100 │────────  Melhor Caso
    └─────────────────────────────────> Vértices
      5    10    15    20
```

**Estratégias para melhorar o desempenho:**

1. **Heurísticas de ordenação:** Tentar vértices com menos vizinhos primeiro
2. **Poda inteligente:** Detectar situações impossíveis antecipadamente
3. **Algoritmos aproximados:** Para grafos grandes, usar heurísticas que não garantem solução ótima
4. **Paralelização:** Explorar diferentes vértices iniciais em paralelo

---

## 🔍 Considerações Finais

### Limitações do Algoritmo

- **Escalabilidade:** Impraticável para grafos com n > 20 vértices
- **Determinístico:** Sempre explora na mesma ordem
- **Sem garantia de otimalidade:** Encontra um caminho, não necessariamente o "melhor"

### Possíveis Melhorias

1. **Heurísticas:** Implementar estratégias de escolha de vértices
2. **Memoização:** Armazenar estados já visitados
3. **Algoritmos genéticos:** Para grafos grandes
4. **Programação dinâmica:** Com máscaras de bits (Held-Karp)

### Aplicações Práticas

- Roteamento de veículos
- Sequenciamento de DNA
- Planejamento de visitas
- Otimização de circuitos
- Quebra-cabeças e jogos

---

## 📚 Referências

1. Cormen, T. H., et al. (2009). _Introduction to Algorithms_ (3rd ed.). MIT Press.
2. Sipser, M. (2012). _Introduction to the Theory of Computation_. Cengage Learning.
3. Garey, M. R., & Johnson, D. S. (1979). _Computers and Intractability: A Guide to the Theory of NP-Completeness_. W.H. Freeman.
4. ARAMUNI, João Paulo. Fundamentos de Projeto e Análise de Algoritmos - Material de Aula.

---

## 👨‍💻 Autor

**Luiz Paulo Saud Gonçalves**  
Curso: Engenharia de Software  
Disciplina: Fundamentos de Projeto e Análise de Algoritmos  
Instituição: PUC Minas

---

## 📄 Licença

Este projeto foi desenvolvido para fins acadêmicos.
