"""0/1 Knapsack dynamic programming for selecting parcels."""

def knapsack(parcels, capacity):
    """
    Maximize total priority without exceeding vehicle capacity.

    Each parcel can be selected at most once.
    Parcel weights must be non-negative integers.

    Returns a dictionary containing selected parcels, total weight,
    total priority, and the DP table.
    """
    if capacity < 0:
        raise ValueError("Vehicle capacity cannot be negative.")

    if any(not isinstance(p["weight"], int) or p["weight"] < 0 for p in parcels):
        raise ValueError("Every parcel weight must be a non-negative integer.")

    n = len(parcels)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["priority"]

        for current_capacity in range(capacity + 1):
            # Option 1: do not include this parcel.
            dp[i][current_capacity] = dp[i - 1][current_capacity]

            # Option 2: include it, if it fits.
            if weight <= current_capacity:
                include_value = value + dp[i - 1][current_capacity - weight]
                dp[i][current_capacity] = max(
                    dp[i][current_capacity], include_value
                )

    # Backtrack through the DP table to identify selected parcels.
    selected = []
    remaining_capacity = capacity

    for i in range(n, 0, -1):
        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            remaining_capacity -= parcel["weight"]

    selected.reverse()

    return {
        "selected_parcels": selected,
        "total_weight": sum(p["weight"] for p in selected),
        "total_priority": sum(p["priority"] for p in selected),
        "dp_table": dp,
    }


def print_dp_table(parcels, dp_table):
    """Print the DP table in a readable format."""
    capacity_count = len(dp_table[0]) - 1
    print("\nKnapsack DP Table")
    print("Rows: parcels considered; columns: vehicle capacity")
    print("      " + " ".join(f"{c:4}" for c in range(capacity_count + 1)))

    for row_index, row in enumerate(dp_table):
        label = "None" if row_index == 0 else parcels[row_index - 1]["id"]
        print(f"{label:>6} " + " ".join(f"{value:4}" for value in row))
