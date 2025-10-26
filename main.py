"""
Algoritmo para encontrar Caminho Hamiltoniano em um Grafo
Autor: Luiz Paulo Saud Goncalves
Descrição: Implementação de algoritmo de backtracking para encontrar um caminho
           que visite cada vértice exatamente uma vez em um grafo.
"""


class GrafoHamiltoniano:
    """
    Classe para representar um grafo e encontrar Caminho Hamiltoniano.
    """

    def __init__(self, num_vertices, orientado=False):
        """
        Inicializa o grafo.

        Args:
            num_vertices (int): Número de vértices do grafo
            orientado (bool): Define se o grafo é orientado ou não
        """
        self.num_vertices = num_vertices
        self.orientado = orientado
        # Grafo representado como lista de adjacências
        self.grafo = [[] for _ in range(num_vertices)]

    def adicionar_aresta(self, u, v):
        """
        Adiciona uma aresta ao grafo.

        Args:
            u (int): Vértice de origem
            v (int): Vértice de destino
        """
        self.grafo[u].append(v)
        # Se o grafo não é orientado, adiciona a aresta reversa
        if not self.orientado:
            self.grafo[v].append(u)

    def eh_seguro(self, v, pos, caminho):
        """
        Verifica se é seguro adicionar o vértice v na posição pos do caminho.

        Args:
            v (int): Vértice a ser verificado
            pos (int): Posição atual no caminho
            caminho (list): Caminho atual sendo construído

        Returns:
            bool: True se é seguro adicionar o vértice, False caso contrário
        """
        # Verifica se existe aresta do último vértice do caminho para v
        if v not in self.grafo[caminho[pos - 1]]:
            return False

        # Verifica se o vértice já está no caminho
        if v in caminho:
            return False

        return True

    def backtracking_hamiltoniano(self, caminho, pos):
        """
        Função recursiva de backtracking para encontrar Caminho Hamiltoniano.

        Args:
            caminho (list): Lista representando o caminho atual
            pos (int): Posição atual no caminho

        Returns:
            bool: True se encontrou um Caminho Hamiltoniano, False caso contrário
        """
        # Caso base: se todos os vértices estão incluídos no caminho
        if pos == self.num_vertices:
            return True

        # Tenta adicionar diferentes vértices ao caminho
        for v in range(self.num_vertices):
            if self.eh_seguro(v, pos, caminho):
                caminho[pos] = v

                # Recursivamente constrói o resto do caminho
                if self.backtracking_hamiltoniano(caminho, pos + 1):
                    return True

                # Backtracking: remove o vértice se não levou a uma solução
                caminho[pos] = -1

        return False

    def encontrar_caminho_hamiltoniano(self, vertice_inicial=0):
        """
        Encontra um Caminho Hamiltoniano começando de um vértice específico.

        Args:
            vertice_inicial (int): Vértice de onde começar a busca

        Returns:
            list ou None: Lista com o caminho se encontrado, None caso contrário
        """
        # Inicializa o caminho com -1 (vazio)
        caminho = [-1] * self.num_vertices

        # Coloca o vértice inicial no caminho
        caminho[0] = vertice_inicial

        # Chama a função de backtracking
        if self.backtracking_hamiltoniano(caminho, 1):
            return caminho
        else:
            return None

    def buscar_todos_caminhos(self):
        """
        Tenta encontrar Caminho Hamiltoniano começando de cada vértice.

        Returns:
            list ou None: Caminho encontrado ou None
        """
        for vertice in range(self.num_vertices):
            caminho = self.encontrar_caminho_hamiltoniano(vertice)
            if caminho:
                return caminho
        return None

    def exibir_grafo(self):
        """
        Exibe a representação do grafo.
        """
        print("\nRepresentação do Grafo (Lista de Adjacências):")
        for i in range(self.num_vertices):
            print(f"Vértice {i}: {self.grafo[i]}")


def exemplo_1():
    """
    Exemplo 1: Grafo simples com Caminho Hamiltoniano
    """
    print("\n" + "=" * 60)
    print("EXEMPLO 1: Grafo Não-Orientado com 5 vértices")
    print("=" * 60)

    # Cria um grafo não-orientado com 5 vértices
    g = GrafoHamiltoniano(5, orientado=False)

    # Adiciona arestas
    g.adicionar_aresta(0, 1)
    g.adicionar_aresta(1, 2)
    g.adicionar_aresta(2, 3)
    g.adicionar_aresta(3, 4)
    g.adicionar_aresta(4, 0)
    g.adicionar_aresta(1, 4)

    g.exibir_grafo()

    # Busca Caminho Hamiltoniano
    print("\nBuscando Caminho Hamiltoniano...")
    caminho = g.buscar_todos_caminhos()

    if caminho:
        print(f"✓ Caminho Hamiltoniano encontrado: {caminho}")
    else:
        print("✗ Não existe Caminho Hamiltoniano neste grafo.")


def exemplo_2():
    """
    Exemplo 2: Grafo orientado
    """
    print("\n" + "=" * 60)
    print("EXEMPLO 2: Grafo Orientado com 4 vértices")
    print("=" * 60)

    # Cria um grafo orientado com 4 vértices
    g = GrafoHamiltoniano(4, orientado=True)

    # Adiciona arestas direcionadas
    g.adicionar_aresta(0, 1)
    g.adicionar_aresta(1, 2)
    g.adicionar_aresta(2, 3)
    g.adicionar_aresta(0, 2)
    g.adicionar_aresta(1, 3)

    g.exibir_grafo()

    # Busca Caminho Hamiltoniano
    print("\nBuscando Caminho Hamiltoniano...")
    caminho = g.buscar_todos_caminhos()

    if caminho:
        print(f"✓ Caminho Hamiltoniano encontrado: {caminho}")
    else:
        print("✗ Não existe Caminho Hamiltoniano neste grafo.")


def exemplo_3():
    """
    Exemplo 3: Grafo sem Caminho Hamiltoniano
    """
    print("\n" + "=" * 60)
    print("EXEMPLO 3: Grafo SEM Caminho Hamiltoniano")
    print("=" * 60)

    # Cria um grafo com 4 vértices
    g = GrafoHamiltoniano(4, orientado=False)

    # Adiciona arestas que não formam um Caminho Hamiltoniano
    g.adicionar_aresta(0, 1)
    g.adicionar_aresta(1, 2)
    g.adicionar_aresta(2, 0)
    # Vértice 3 está isolado (sem conexões)

    g.exibir_grafo()

    # Busca Caminho Hamiltoniano
    print("\nBuscando Caminho Hamiltoniano...")
    caminho = g.buscar_todos_caminhos()

    if caminho:
        print(f"✓ Caminho Hamiltoniano encontrado: {caminho}")
    else:
        print("✗ Não existe Caminho Hamiltoniano neste grafo.")


def exemplo_4():
    """
    Exemplo 4: Grafo completo (todos os vértices conectados)
    """
    print("\n" + "=" * 60)
    print("EXEMPLO 4: Grafo Completo K5")
    print("=" * 60)

    # Cria um grafo completo com 5 vértices
    g = GrafoHamiltoniano(5, orientado=False)

    # Adiciona todas as arestas possíveis
    for i in range(5):
        for j in range(i + 1, 5):
            g.adicionar_aresta(i, j)

    g.exibir_grafo()

    # Busca Caminho Hamiltoniano
    print("\nBuscando Caminho Hamiltoniano...")
    caminho = g.buscar_todos_caminhos()

    if caminho:
        print(f"✓ Caminho Hamiltoniano encontrado: {caminho}")
    else:
        print("✗ Não existe Caminho Hamiltoniano neste grafo.")


def menu_interativo():
    """
    Menu interativo para o usuário criar seu próprio grafo.
    """
    print("\n" + "=" * 60)
    print("MODO INTERATIVO: Crie seu próprio grafo")
    print("=" * 60)

    try:
        num_vertices = int(input("\nQuantos vértices o grafo terá? "))
        if num_vertices <= 0:
            print("Número de vértices deve ser positivo!")
            return

        tipo = input("O grafo é orientado? (s/n): ").lower()
        orientado = tipo == "s"

        g = GrafoHamiltoniano(num_vertices, orientado)

        print(f"\nVértices numerados de 0 a {num_vertices - 1}")
        print("Digite as arestas (formato: origem destino)")
        print("Digite 'fim' quando terminar de adicionar arestas")

        while True:
            entrada = input("Aresta (ou 'fim'): ").strip()
            if entrada.lower() == "fim":
                break

            try:
                u, v = map(int, entrada.split())
                if 0 <= u < num_vertices and 0 <= v < num_vertices:
                    g.adicionar_aresta(u, v)
                    print(f"  ✓ Aresta {u} -> {v} adicionada")
                else:
                    print(f"  ✗ Vértices devem estar entre 0 e {num_vertices - 1}")
            except:
                print("  ✗ Formato inválido! Use: origem destino")

        g.exibir_grafo()

        print("\nBuscando Caminho Hamiltoniano...")
        caminho = g.buscar_todos_caminhos()

        if caminho:
            print(f"\n✓ Caminho Hamiltoniano encontrado: {caminho}")
        else:
            print("\n✗ Não existe Caminho Hamiltoniano neste grafo.")

    except ValueError:
        print("Entrada inválida!")


def main():
    """
    Função principal do programa.
    """
    print("=" * 60)
    print("ALGORITMO PARA CAMINHO HAMILTONIANO")
    print("Trabalho Individual 3 - FPAA")
    print("=" * 60)

    # Executa os exemplos
    exemplo_1()
    exemplo_2()
    exemplo_3()
    exemplo_4()

    # Menu interativo
    print("\n" + "=" * 60)
    resposta = input("\nDeseja criar um grafo personalizado? (s/n): ").lower()
    if resposta == "s":
        menu_interativo()

    print("\n" + "=" * 60)
    print("Programa finalizado!")
    print("=" * 60)


if __name__ == "__main__":
    main()
