"""Benchmark sorting, knapsack, Dijkstra, and nearest-neighbor TSP."""

import random
import sys
import time
from pathlib import Path

import matplotlib.pyplot as plt

# Allow this file to be run directly from the project root or performance folder.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from algorithms.sorting import bubble_sort, merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import build_graph, dijkstra
from algorithms.tsp import nearest_neighbor_tsp


def measure_seconds(function):
    start_time = time.perf_counter()
    function()
    return time.perf_counter() - start_time


def make_parcels(count, seed=42):
    rng = random.Random(seed + count)
    return [
        {
            "id": f"P{i}",
            "weight": rng.randint(1, 10),
            "priority": rng.randint(1, 100),
            "deadline": f"2026-12-{rng.randint(1, 28):02d}",
        }
        for i in range(count)
    ]


def make_complete_graph(node_count, seed=42):
    rng = random.Random(seed + node_count)
    edges = []
    nodes = [f"L{i}" for i in range(node_count)]

    for i in range(node_count):
        for j in range(i + 1, node_count):
            edges.append((nodes[i], nodes[j], rng.randint(1, 30)))

    return nodes, edges


def benchmark():
    sizes = [10, 20, 40, 80]
    results = {
        "Bubble sort": [],
        "Merge sort": [],
        "Knapsack DP": [],
        "Dijkstra": [],
        "Nearest Neighbor TSP": [],
    }

    for size in sizes:
        parcels = make_parcels(size)
        sort_key = lambda item: (-item["priority"], item["deadline"])

        results["Bubble sort"].append(
            measure_seconds(lambda: bubble_sort(parcels, key=sort_key))
        )
        results["Merge sort"].append(
            measure_seconds(lambda: merge_sort(parcels, key=sort_key))
        )
        results["Knapsack DP"].append(
            measure_seconds(lambda: knapsack(parcels, capacity=100))
        )

        nodes, edges = make_complete_graph(size + 1)
        graph = build_graph(edges)
        results["Dijkstra"].append(
            measure_seconds(lambda: dijkstra(graph, nodes[0]))
        )

        # In a complete graph, each edge is already a direct pairwise distance.
        matrix = {node: {} for node in nodes}
        for start, end, weight in edges:
            matrix[start][end] = weight
            matrix[end][start] = weight
        results["Nearest Neighbor TSP"].append(
            measure_seconds(lambda: nearest_neighbor_tsp(matrix, nodes[0]))
        )

    print("\nRUNTIME RESULTS (seconds)")
    print(f'{"Input size":<14}' + "".join(f"{name:>24}" for name in results))
    for index, size in enumerate(sizes):
        print(
            f"{size:<14}"
            + "".join(f"{results[name][index]:>24.8f}" for name in results)
        )

    output_path = PROJECT_ROOT / "performance" / "runtime_comparison.png"
    plt.figure(figsize=(10, 6))
    for name, times in results.items():
        plt.plot(sizes, times, marker="o", label=name)

    plt.xlabel("Input size")
    plt.ylabel("Execution time (seconds)")
    plt.title("Mini-Courier Planner: Algorithm Runtime Comparison")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

    print(f"\nRuntime chart saved to: {output_path}")
    print("Benchmark completed.")


if __name__ == "__main__":
    benchmark()
