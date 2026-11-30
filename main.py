
"""Main entry point for the Mini-Courier Planner."""

from courier import plan_courier_trip
from utils import load_json, format_route
from algorithms.knapsack import print_dp_table


def main():
    parcels = load_json("data/parcels.json")
    location_data = load_json("data/locations.json")
    vehicle_capacity = location_data["vehicle_capacity"]

    result = plan_courier_trip(parcels, location_data, vehicle_capacity)

    print("=" * 65)
    print("                 MINI-COURIER PLANNER")
    print("=" * 65)

    print("\n1. PARCELS SORTED BY PRIORITY AND DEADLINE")
    for parcel in result["prioritized_parcels"]:
        print(
            f'{parcel["id"]}: {parcel["name"]} | '
            f'Priority: {parcel["priority"]} | '
            f'Deadline: {parcel["deadline"]} | '
            f'Weight: {parcel["weight"]} kg'
        )

    print("\n2. OPTIMAL PACKING PLAN")
    for parcel in result["selected_parcels"]:
        print(f'- {parcel["id"]}: {parcel["name"]} ({parcel["weight"]} kg)')
    print(f'Total weight: {result["packing"]["total_weight"]} kg')
    print(f'Vehicle capacity: {vehicle_capacity} kg')
    print(f'Total priority value: {result["packing"]["total_priority"]}')

    print_dp_table(
        result["prioritized_parcels"],
        result["packing"]["dp_table"]
    )

    print("\n3. SHORTEST-PATH DISTANCES BETWEEN REQUIRED LOCATIONS")
    for (source, destination), path in result["path_details"].items():
        if source != destination:
            distance = result["distance_matrix"][source][destination]
            print(f"{source} -> {destination}: {format_route(path)} ({distance} km)")

    print("\n4. APPROXIMATE DELIVERY TOUR")
    print("Delivery route:", format_route(result["route"]))
    print(f'Total route distance: {result["route_distance"]} km')

    print("\nNote: Nearest Neighbor gives an approximate TSP route,")
    print("not a guarantee of the globally shortest possible tour.")
    print("=" * 65)


if __name__ == "__main__":
    main()
