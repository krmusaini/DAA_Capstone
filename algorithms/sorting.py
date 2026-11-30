"""Sorting algorithms used to prioritize courier parcels."""

def bubble_sort(parcels, key=None):
    """Return a new list sorted in ascending order using bubble sort."""
    key = key or (lambda item: item)
    result = parcels[:]
    n = len(result)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if key(result[j]) > key(result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def merge_sort(parcels, key=None):
    """Return a new list sorted in ascending order using merge sort."""
    key = key or (lambda item: item)

    if len(parcels) <= 1:
        return parcels[:]

    middle = len(parcels) // 2
    left = merge_sort(parcels[:middle], key)
    right = merge_sort(parcels[middle:], key)

    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def prioritize_parcels(parcels):
    """
    Sort by highest priority first, then earliest deadline.
    The deadline is stored as an ISO date string (YYYY-MM-DD), so
    lexicographic ordering is chronological.
    """
    return merge_sort(
        parcels,
        key=lambda parcel: (-parcel["priority"], parcel["deadline"])
    )
