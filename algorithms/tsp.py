"""Nearest Neighbor approximation for the Traveling Salesperson Problem."""

def nearest_neighbor_tsp(distance_matrix, start):
    """
    Visit every destination once, then return to start.

    distance_matrix is a dictionary of dictionaries:
    distance_matrix[from_node][to_node] = shortest distance.
    """
    if start not in distance_matrix:
        raise ValueError(f"Starting location {start!r} is missing.")

    unvisited = set(distance_matrix.keys())
    unvisited.discard(start)

    route = [start]
    total_distance = 0
    current = start

    while unvisited:
        reachable = [
            (distance_matrix[current].get(candidate, float("inf")), candidate)
            for candidate in unvisited
        ]
        next_distance, next_node = min(reachable)

        if next_distance == float("inf"):
            raise ValueError("Some delivery locations are unreachable.")

        route.append(next_node)
        total_distance += next_distance
        unvisited.remove(next_node)
        current = next_node

    return_distance = distance_matrix[current].get(start, float("inf"))
    if return_distance == float("inf"):
        raise ValueError("The route cannot return to the depot.")

    route.append(start)
    total_distance += return_distance

    return route, total_distance
