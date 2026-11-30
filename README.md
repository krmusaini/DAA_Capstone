# Mini-Courier Planner

A Python capstone prototype that prioritizes parcels, selects parcels under a vehicle weight limit, calculates shortest paths, and creates an approximate delivery tour.

## Requirements
- Python 3.10 or newer
- matplotlib

## Setup (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the courier planner

From the project root:

```powershell
python main.py
```

## Run performance tests

From the project root:

```powershell
python performance/benchmark.py
```

The benchmark prints runtimes and creates `performance/runtime_comparison.png`.

## Project algorithms
- Merge sort: sorts parcels by descending priority and then earliest deadline.
- 0/1 Knapsack dynamic programming: maximizes total priority under the vehicle capacity.
- Dijkstra: calculates shortest road distances from each required location.
- Nearest Neighbor TSP: creates an approximate tour that starts and ends at the depot.

## Data files
- `data/parcels.json`: parcel attributes.
- `data/locations.json`: depot, vehicle capacity, and undirected road edges.

## Notes
Parcel weights and vehicle capacity are integer kilograms because the DP table uses integer capacity units. Road distances must be non-negative. The Nearest Neighbor TSP method is a heuristic and does not guarantee the globally optimal tour.
