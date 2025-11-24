from collections import deque


class Graph:

    def __init__(self, num_vertices):
        """
        Initialise un graphe avec num_vertices sommets.

        Args:
            num_vertices (int): Nombre de sommets dans le graphe
        """
        self.num_vertices = num_vertices
        self.adj_lists = [[] for _ in range(num_vertices)]

    def add_edge(self, src, dest):
        """
        Ajoute une arête entre src et dest.
        Puisque le graphe est non-orienté, on ajoute dans les deux sens.

        Args:
            src (int): Sommet source
            dest (int): Sommet destination
        """
        self.adj_lists[src].append(dest)
        self.adj_lists[dest].append(src)

    def print_graph(self):
        print("\n📊 Structure du graphe (listes d'adjacence):")
        for vertex in range(self.num_vertices):
            print(f"Sommet {vertex}: {self.adj_lists[vertex]}")


def BFS(graph, start_vertex):
    """
    Parcours en largeur (BFS) du graphe à partir de start_vertex.

    Args:
        graph (Graph): Le graphe à parcourir
        start_vertex (int): Le sommet de départ
    """
    visited = [False] * graph.num_vertices
    queue = deque()
    queue.append(start_vertex)
    visited[start_vertex] = True

    print(f"\n🔍 BFS à partir du sommet {start_vertex}:")
    print("Ordre de visite: ", end="")

    while queue:
        current_vertex = queue.popleft()
        print(current_vertex, end=" ")

        for neighbor in graph.adj_lists[current_vertex]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)

    print()


def DFS_recursive(graph, start_vertex):
    """
    Parcours en profondeur (DFS) récursif du graphe.

    Args:
        graph (Graph): Le graphe à parcourir
        start_vertex (int): Le sommet de départ
    """
    visited = [False] * graph.num_vertices

    print(f"\n🔍 DFS (récursif) à partir du sommet {start_vertex}:")
    print("Ordre de visite: ", end="")

    def dfs_helper(vertex):
        visited[vertex] = True
        print(vertex, end=" ")

        for neighbor in graph.adj_lists[vertex]:
            if not visited[neighbor]:
                dfs_helper(neighbor)

    dfs_helper(start_vertex)
    print()


def DFS_iterative(graph, start_vertex):
    """
    Parcours en profondeur (DFS) itératif avec une pile explicite.

    Args:
        graph (Graph): Le graphe à parcourir
        start_vertex (int): Le sommet de départ
    """
    visited = [False] * graph.num_vertices
    stack = []
    stack.append(start_vertex)
    visited[start_vertex] = True

    print(f"\n🔍 DFS (itératif) à partir du sommet {start_vertex}:")
    print("Ordre de visite: ", end="")

    while stack:
        current_vertex = stack.pop()
        print(current_vertex, end=" ")

        for neighbor in graph.adj_lists[current_vertex]:
            if not visited[neighbor]:
                visited[neighbor] = True
                stack.append(neighbor)

    print()


def main():

    print("=" * 60)
    print("TP GRAPHES - Parcours BFS et DFS")
    print("=" * 60)

    print("\n📝 Construction du graphe:")
    print("""
    0 --- 1 --- 2
    |     |
    3 --- 4
    """)

    graph = Graph(5)

    edges = [(0, 1), (0, 3), (1, 2), (1, 4), (3, 4)]
    print("Arêtes ajoutées:", edges)

    for src, dest in edges:
        graph.add_edge(src, dest)

    graph.print_graph()

    print("\n" + "=" * 60)
    print("TESTS DES PARCOURS")
    print("=" * 60)

    BFS(graph, 0)
    DFS_recursive(graph, 0)
    DFS_iterative(graph, 0)

    print("\n" + "-" * 60)
    print("Tests à partir du sommet 2:")
    print("-" * 60)

    BFS(graph, 2)
    DFS_recursive(graph, 2)

    print("\n" + "=" * 60)
    print("✅ Tests terminés avec succès!")
    print("=" * 60)


if __name__ == "__main__":
    main()