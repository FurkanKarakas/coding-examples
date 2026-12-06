"""Single-source shortest paths using Dijkstra's algorithm.

Dijkstra's algorithm works for weighted directed or undirected graphs when all
edge weights are non-negative. Negative weights can make a vertex's distance
change after it has been processed, so use Bellman-Ford for graphs that may
contain them. Unreachable vertices have distance math.inf.
"""

import heapq
import math


def dijkstra(graph: list[list[tuple[int, int]]], source: int) -> list[int | float]:
    """Return the shortest distance from source to every vertex."""
    if not 0 <= source < len(graph):
        raise ValueError("source must be a valid vertex")
    if any(weight < 0 for neighbors in graph for _, weight in neighbors):
        raise ValueError(
            "Dijkstra's algorithm requires non-negative edge weights")

    distances: list[int | float] = [math.inf] * len(graph)
    distances[source] = 0
    min_heap = [(0, source)]

    while min_heap:
        distance, vertex = heapq.heappop(min_heap)
        if distance > distances[vertex]:
            continue

        for neighbor, weight in graph[vertex]:
            new_distance = distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(min_heap, (new_distance, neighbor))

    return distances


if __name__ == "__main__":
    vertex_count = 5
    undirected_edges = [
        (0, 1, 4),
        (0, 2, 1),
        (2, 1, 2),
        (1, 3, 1),
        (2, 3, 5),
        (3, 4, 3),
    ]

    graph: list[list[tuple[int, int]]] = [[] for _ in range(vertex_count)]
    for start, end, weight in undirected_edges:
        graph[start].append((end, weight))
        graph[end].append((start, weight))

    print(dijkstra(graph, source=0))  # [0, 3, 1, 4, 7]
