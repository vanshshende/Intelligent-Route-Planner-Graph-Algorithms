# src/graph.py

class Graph:
    def __init__(self):
        # Adjacency List
        self.graph = {}

    def add_node(self, node):
        if node not in self.graph:
            self.graph[node] = []

    def add_edge(self, source, destination, distance):
        # Add nodes if they don't exist
        self.add_node(source)
        self.add_node(destination)

        # Undirected graph
        self.graph[source].append((destination, distance))
        self.graph[destination].append((source, distance))

    def display_graph(self):
        print("\nAdjacency List Representation:\n")

        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")