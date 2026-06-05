# src/dijkstra.py

import heapq


def dijkstra(graph, start):

    distances = {}

    for node in graph:
        distances[node] = float('inf')

    distances[start] = 0

    parent = {}

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_node]:
            continue

        for neighbour, weight in graph[current_node]:

            distance = current_distance + weight

            if distance < distances[neighbour]:

                distances[neighbour] = distance

                parent[neighbour] = current_node

                heapq.heappush(
                    priority_queue,
                    (distance, neighbour)
                )

    return distances, parent