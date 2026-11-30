"""Dijkstra's shortest-path algorithm for a weighted road graph."""

import heapq


def build_graph(edges):
    """Build an undirected adjacency-list graph from [start, end, distance]."""
    graph = {}

    for start, end, distance in edges:
        if distance < 0:
            raise ValueError("Dijkstra's algorithm requires non-negative edges.")
        graph.setdefault(start, []).append((end, distance))
        graph.setdefault(end, []).append((start, distance))

    return graph


def dijkstra(graph, start):
    """
    Return (distances, previous).

    distances[node] is the shortest distance from start.
    previous stores the predecessor used to reconstruct each shortest path.
    """
    if start not in graph:
        graph = dict(graph)
        graph[start] = []

    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, edge_weight in graph[current_node]:
            new_distance = current_distance + edge_weight

            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (new_distance, neighbor))

    return distances, previous


def reconstruct_path(previous, start, destination):
    """Reconstruct the shortest path from start to destination."""
    if start == destination:
        return [start]

    path = []
    current = destination

    while current is not None:
        path.append(current)
        if current == start:
            break
        current = previous.get(current)

    if not path or path[-1] != start:
        return []

    return list(reversed(path))
