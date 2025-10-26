"""
Visualização Gráfica do Caminho Hamiltoniano
Autor: Luiz Paulo Saud Goncalves
Descrição: Módulo para desenhar grafos e destacar o Caminho Hamiltoniano
           utilizando NetworkX e Matplotlib.
"""

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import FancyBboxPatch


class VisualizadorGrafo:
    """
    Classe para visualizar grafos e caminhos hamiltonianos.
    """

    def __init__(self, grafo_obj):
        """
        Inicializa o visualizador com um objeto GrafoHamiltoniano.

        Args:
            grafo_obj: Instância da classe GrafoHamiltoniano
        """
        self.grafo_obj = grafo_obj
        self.G = nx.DiGraph() if grafo_obj.orientado else nx.Graph()
        self._construir_networkx()

    def _construir_networkx(self):
        """
        Constrói o grafo NetworkX a partir do objeto GrafoHamiltoniano.
        """
        # Adiciona vértices
        self.G.add_nodes_from(range(self.grafo_obj.num_vertices))

        # Adiciona arestas
        for u in range(self.grafo_obj.num_vertices):
            for v in self.grafo_obj.grafo[u]:
                # Evita duplicatas em grafos não-orientados
                if self.grafo_obj.orientado or u < v:
                    self.G.add_edge(u, v)

    def desenhar_grafo_original(self, salvar=False, nome_arquivo="grafo_original.png"):
        """
        Desenha o grafo original sem destacar nenhum caminho.

        Args:
            salvar (bool): Se True, salva a imagem em arquivo
            nome_arquivo (str): Nome do arquivo para salvar
        """
        plt.figure(figsize=(12, 8))

        # Define o layout do grafo
        pos = self._obter_layout()

        # Desenha o grafo
        nx.draw_networkx_nodes(
            self.G, pos, node_color="lightblue", node_size=1000, alpha=0.9
        )

        nx.draw_networkx_labels(
            self.G, pos, font_size=16, font_weight="bold", font_family="sans-serif"
        )

        nx.draw_networkx_edges(
            self.G,
            pos,
            edge_color="gray",
            width=2,
            alpha=0.6,
            arrows=self.grafo_obj.orientado,
            arrowsize=20,
            arrowstyle="->",
        )

        # Título e configurações
        tipo = "Orientado" if self.grafo_obj.orientado else "Não-Orientado"
        plt.title(
            f"Grafo {tipo} - {self.grafo_obj.num_vertices} Vértices",
            fontsize=18,
            fontweight="bold",
            pad=20,
        )

        plt.axis("off")
        plt.tight_layout()

        if salvar:
            plt.savefig(
                nome_arquivo,
                dpi=300,
                bbox_inches="tight",
                facecolor="white",
                edgecolor="none",
            )
            print(f"✓ Grafo salvo em: {nome_arquivo}")

        plt.show()

    def desenhar_caminho_hamiltoniano(
        self, caminho, salvar=False, nome_arquivo="caminho_hamiltoniano.png"
    ):
        """
        Desenha o grafo destacando o Caminho Hamiltoniano encontrado.

        Args:
            caminho (list): Lista de vértices representando o caminho
            salvar (bool): Se True, salva a imagem em arquivo
            nome_arquivo (str): Nome do arquivo para salvar
        """
        if caminho is None:
            print("Nenhum caminho para visualizar!")
            return

        plt.figure(figsize=(14, 10))

        # Define o layout do grafo
        pos = self._obter_layout()

        # Separa arestas do caminho das outras arestas
        arestas_caminho = [
            (caminho[i], caminho[i + 1]) for i in range(len(caminho) - 1)
        ]
        arestas_outras = [
            aresta
            for aresta in self.G.edges()
            if aresta not in arestas_caminho
            and (aresta[1], aresta[0]) not in arestas_caminho
        ]

        # Desenha arestas que NÃO fazem parte do caminho (em cinza claro)
        nx.draw_networkx_edges(
            self.G,
            pos,
            edgelist=arestas_outras,
            edge_color="lightgray",
            width=1.5,
            alpha=0.3,
            arrows=self.grafo_obj.orientado,
            arrowsize=15,
            arrowstyle="->",
        )

        # Desenha arestas do CAMINHO HAMILTONIANO (em vermelho/laranja)
        nx.draw_networkx_edges(
            self.G,
            pos,
            edgelist=arestas_caminho,
            edge_color="red",
            width=4,
            alpha=0.9,
            arrows=self.grafo_obj.orientado,
            arrowsize=25,
            arrowstyle="->",
            connectionstyle="arc3,rad=0.1",
        )

        # Cores dos nós: verde para início, vermelho para fim, amarelo para intermediários
        cores_nos = []
        for node in self.G.nodes():
            if node == caminho[0]:
                cores_nos.append("lightgreen")  # Início
            elif node == caminho[-1]:
                cores_nos.append("lightcoral")  # Fim
            else:
                cores_nos.append("lightyellow")  # Intermediários

        # Desenha os nós
        nx.draw_networkx_nodes(
            self.G,
            pos,
            node_color=cores_nos,
            node_size=1200,
            alpha=0.95,
            edgecolors="black",
            linewidths=2,
        )

        # Desenha os rótulos dos vértices
        nx.draw_networkx_labels(
            self.G, pos, font_size=18, font_weight="bold", font_family="sans-serif"
        )

        # Adiciona números de ordem no caminho
        ordem_labels = {caminho[i]: f"({i+1})" for i in range(len(caminho))}
        pos_ordem = {k: (v[0], v[1] - 0.15) for k, v in pos.items()}
        nx.draw_networkx_labels(
            self.G,
            pos_ordem,
            ordem_labels,
            font_size=10,
            font_color="blue",
            font_weight="bold",
        )

        # Título
        tipo = "Orientado" if self.grafo_obj.orientado else "Não-Orientado"
        plt.title(
            f"Caminho Hamiltoniano - Grafo {tipo}\n"
            + f'Caminho: {" → ".join(map(str, caminho))}',
            fontsize=18,
            fontweight="bold",
            pad=20,
        )

        # Legenda
        legenda_elementos = [
            plt.Line2D(
                [0],
                [0],
                marker="o",
                color="w",
                markerfacecolor="lightgreen",
                markersize=12,
                label="Vértice Inicial",
                markeredgecolor="black",
                markeredgewidth=2,
            ),
            plt.Line2D(
                [0],
                [0],
                marker="o",
                color="w",
                markerfacecolor="lightcoral",
                markersize=12,
                label="Vértice Final",
                markeredgecolor="black",
                markeredgewidth=2,
            ),
            plt.Line2D(
                [0],
                [0],
                marker="o",
                color="w",
                markerfacecolor="lightyellow",
                markersize=12,
                label="Vértices Intermediários",
                markeredgecolor="black",
                markeredgewidth=2,
            ),
            plt.Line2D(
                [0], [0], color="red", linewidth=4, label="Caminho Hamiltoniano"
            ),
            plt.Line2D(
                [0],
                [0],
                color="lightgray",
                linewidth=1.5,
                label="Outras Arestas",
                alpha=0.5,
            ),
        ]

        plt.legend(
            handles=legenda_elementos,
            loc="upper left",
            fontsize=11,
            framealpha=0.9,
            shadow=True,
        )

        plt.axis("off")
        plt.tight_layout()

        if salvar:
            plt.savefig(
                nome_arquivo,
                dpi=300,
                bbox_inches="tight",
                facecolor="white",
                edgecolor="none",
            )
            print(f"✓ Caminho Hamiltoniano salvo em: {nome_arquivo}")

        plt.show()

    def _obter_layout(self):
        """
        Obtém o layout adequado para o grafo.

        Returns:
            dict: Posições dos nós
        """
        n = self.grafo_obj.num_vertices

        # Para grafos pequenos, usa layout circular
        if n <= 8:
            return nx.circular_layout(self.G, scale=2)
        # Para grafos médios, usa spring layout
        elif n <= 15:
            return nx.spring_layout(self.G, k=2, iterations=50, seed=42)
        # Para grafos grandes, usa kamada_kawai
        else:
            return nx.kamada_kawai_layout(self.G, scale=2)

    def visualizar_completo(self, caminho=None, salvar_imagens=False):
        """
        Visualiza tanto o grafo original quanto o caminho (se existir).

        Args:
            caminho (list): Caminho hamiltoniano encontrado
            salvar_imagens (bool): Se True, salva as imagens em arquivos
        """
        print("\n" + "=" * 60)
        print("VISUALIZAÇÃO DO GRAFO")
        print("=" * 60)

        # Mostra o grafo original
        print("\n1. Desenhando grafo original...")
        self.desenhar_grafo_original(salvar=salvar_imagens)

        # Mostra o caminho se existir
        if caminho:
            print("\n2. Desenhando Caminho Hamiltoniano...")
            self.desenhar_caminho_hamiltoniano(caminho, salvar=salvar_imagens)
        else:
            print("\n✗ Nenhum Caminho Hamiltoniano encontrado para visualizar.")


def exemplo_visualizacao_1():
    """
    Exemplo 1: Visualização de grafo não-orientado com caminho.
    """
    from main import GrafoHamiltoniano

    print("\n" + "=" * 60)
    print("EXEMPLO DE VISUALIZAÇÃO 1")
    print("=" * 60)

    # Cria grafo
    g = GrafoHamiltoniano(5, orientado=False)
    g.adicionar_aresta(0, 1)
    g.adicionar_aresta(1, 2)
    g.adicionar_aresta(2, 3)
    g.adicionar_aresta(3, 4)
    g.adicionar_aresta(4, 0)
    g.adicionar_aresta(1, 4)

    # Encontra caminho
    caminho = g.buscar_todos_caminhos()

    # Visualiza
    viz = VisualizadorGrafo(g)
    viz.visualizar_completo(caminho, salvar_imagens=True)


def exemplo_visualizacao_2():
    """
    Exemplo 2: Visualização de grafo orientado.
    """
    from main import GrafoHamiltoniano

    print("\n" + "=" * 60)
    print("EXEMPLO DE VISUALIZAÇÃO 2")
    print("=" * 60)

    # Cria grafo orientado
    g = GrafoHamiltoniano(4, orientado=True)
    g.adicionar_aresta(0, 1)
    g.adicionar_aresta(1, 2)
    g.adicionar_aresta(2, 3)
    g.adicionar_aresta(0, 2)
    g.adicionar_aresta(1, 3)

    # Encontra caminho
    caminho = g.buscar_todos_caminhos()

    # Visualiza
    viz = VisualizadorGrafo(g)
    viz.visualizar_completo(caminho, salvar_imagens=True)


def exemplo_visualizacao_3():
    """
    Exemplo 3: Visualização de grafo completo K6.
    """
    from main import GrafoHamiltoniano

    print("\n" + "=" * 60)
    print("EXEMPLO DE VISUALIZAÇÃO 3: Grafo Completo K6")
    print("=" * 60)

    # Cria grafo completo
    g = GrafoHamiltoniano(6, orientado=False)
    for i in range(6):
        for j in range(i + 1, 6):
            g.adicionar_aresta(i, j)

    # Encontra caminho
    caminho = g.buscar_todos_caminhos()

    # Visualiza
    viz = VisualizadorGrafo(g)
    viz.visualizar_completo(caminho, salvar_imagens=True)


def menu_visualizacao():
    """
    Menu interativo para visualização de grafos.
    """
    from main import GrafoHamiltoniano

    print("\n" + "=" * 60)
    print("MENU DE VISUALIZAÇÃO INTERATIVA")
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

        # Busca caminho
        print("\nBuscando Caminho Hamiltoniano...")
        caminho = g.buscar_todos_caminhos()

        if caminho:
            print(f"✓ Caminho encontrado: {caminho}")
        else:
            print("✗ Nenhum Caminho Hamiltoniano encontrado")

        # Visualiza
        salvar = input("\nDeseja salvar as imagens? (s/n): ").lower() == "s"

        viz = VisualizadorGrafo(g)
        viz.visualizar_completo(caminho, salvar_imagens=salvar)

    except ValueError:
        print("Entrada inválida!")


def main():
    """
    Função principal do módulo de visualização.
    """
    print("=" * 60)
    print("MÓDULO DE VISUALIZAÇÃO - CAMINHO HAMILTONIANO")
    print("=" * 60)
    print("\nEste módulo permite visualizar grafos e Caminhos Hamiltonianos")
    print("usando NetworkX e Matplotlib.\n")

    while True:
        print("\n" + "=" * 60)
        print("MENU PRINCIPAL")
        print("=" * 60)
        print("1. Exemplo 1 - Grafo Não-Orientado (5 vértices)")
        print("2. Exemplo 2 - Grafo Orientado (4 vértices)")
        print("3. Exemplo 3 - Grafo Completo K6")
        print("4. Criar grafo personalizado")
        print("0. Sair")

        escolha = input("\nEscolha uma opção: ").strip()

        if escolha == "1":
            exemplo_visualizacao_1()
        elif escolha == "2":
            exemplo_visualizacao_2()
        elif escolha == "3":
            exemplo_visualizacao_3()
        elif escolha == "4":
            menu_visualizacao()
        elif escolha == "0":
            print("\nEncerrando visualização...")
            break
        else:
            print("Opção inválida!")

    print("\n" + "=" * 60)
    print("Visualização finalizada!")
    print("=" * 60)


if __name__ == "__main__":
    main()
