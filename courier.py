
"""Integration layer connecting sorting, knapsack, Dijkstra, and TSP."""

from algorithms.sorting import prioritize_parcels
from algorithms.knapsack import knapsack
from algorithms.dijkstra import build_graph, dijkstra, reconstruct_path
from algorithms.tsp import nearest_neighbor_tsp


def plan_courier_trip(parcels, location_data, vehicle_capacity):
    """Create a packing plan and approximate delivery route."""
    prioritized = prioritize_parcels(parcels)
    packing = knapsack(prioritized, vehicle_capacity)
    selected = packing["selected_parcels"]

    graph = build_graph(location_data["edges"])
    depot = location_data["depot"]
    destination_nodes = sorted({parcel["destination"] for parcel in selected})
    required_nodes = [depot] + [node for node in destination_nodes if node != depot]

    # Run Dijkstra from each required location to obtain pairwise shortest paths.
    distance_matrix = {}
    path_details = {}

    for source in required_nodes:
        distances, previous = dijkstra(graph, source)
        distance_matrix[source] = {}
        for destination in required_nodes:
            distance_matrix[source][destination] = distances.get(
                destination, float("inf")
            )
            if distances.get(destination, float("inf")) != float("inf"):
                path_details[(source, destination)] = reconstruct_path(
                    previous, source, destination
                )

    if len(required_nodes) == 1:
        route = [depot, depot]
        route_distance = 0
    else:
        route, route_distance = nearest_neighbor_tsp(distance_matrix, depot)

    return {
        "prioritized_parcels": prioritized,
        "selected_parcels": selected,
        "packing": packing,
        "route": route,
        "route_distance": route_distance,
        "distance_matrix": distance_matrix,
        "path_details": path_details,
    }
