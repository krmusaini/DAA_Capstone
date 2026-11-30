# Mini-Courier Planner — Project Notes

## 1. Problem
The system plans one courier trip using a set of parcels, a vehicle weight capacity, and a weighted road network.

## 2. Input Design
Each parcel contains an ID, name, weight in integer kilograms, priority value, delivery deadline, and destination node. The location dataset contains the depot, vehicle capacity, and undirected road edges with non-negative distances.

## 3. Algorithms
- Merge Sort prioritizes parcels by descending priority and ascending deadline.
- 0/1 Knapsack uses dynamic programming to maximize total priority without exceeding vehicle capacity.
- Dijkstra computes shortest distances between required delivery locations.
- Nearest Neighbor TSP chooses the nearest unvisited destination at each step and returns to the depot.

## 4. Complexity
Let n be the number of parcels, W the integer vehicle capacity, V the number of graph vertices, E the number of road edges, and k the number of required delivery locations.

- Bubble Sort: O(n²) time and O(n) additional space because the implementation copies the input.
- Merge Sort: O(n log n) time and O(n) auxiliary space overall.
- 0/1 Knapsack: O(nW) time and O(nW) space for the full DP table.
- Dijkstra with a binary min-heap: O((V + E) log V) time using an adjacency-list representation.
- Nearest Neighbor TSP: O(k²) time using a distance matrix.

## 5. Performance Evidence
Run `python performance/benchmark.py` to measure algorithm execution times for different input sizes. The generated runtime comparison chart and screenshots of program output are included as performance evidence.

## 6. Limitations
Nearest Neighbor is an approximation and may not find the globally shortest tour. The current prototype treats road links as undirected and uses parcel priority as the knapsack value. Delivery deadlines influence parcel sorting but are not independently enforced as knapsack constraints.