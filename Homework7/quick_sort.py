from sort_io import run


def partition(values, low, high):
    pivot = values[high]
    boundary = low
    for scan in range(low, high):
        if values[scan] <= pivot:
            values[boundary], values[scan] = values[scan], values[boundary]
            boundary += 1
    values[boundary], values[high] = values[high], values[boundary]
    return boundary


def sort_range(values, low, high):
    while low < high:
        pivot = partition(values, low, high)
        # Recurse on the shorter side to keep the call stack small.
        if pivot - low < high - pivot:
            sort_range(values, low, pivot - 1)
            low = pivot + 1
        else:
            sort_range(values, pivot + 1, high)
            high = pivot - 1


def quick_sort(values):
    sort_range(values, 0, len(values) - 1)


if __name__ == "__main__":
    run(quick_sort)
