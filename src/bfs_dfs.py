# src/bfs_dfs.py

from collections import deque


def bfs(graph, start):

    visited = set()
    queue = deque([start])

    print("\nBFS Traversal:")

    while queue:

        node = queue.popleft()

        if node not in visited:

            print(node, end=" ")

            visited.add(node)

            for neighbour, _ in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

    print()


def dfs(graph, start):

    visited = set()

    print("\nDFS Traversal:")

    def dfs_helper(node):

        visited.add(node)

        print(node, end=" ")

        for neighbour, _ in graph[node]:

            if neighbour not in visited:
                dfs_helper(neighbour)

    dfs_helper(start)

    print()