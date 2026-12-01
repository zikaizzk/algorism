from sort_io import run


def insertion_sort(values):
    for i in range(1, len(values)):
        key = values[i]
        gap = i
        while gap > 0 and values[gap - 1] > key:
            values[gap] = values[gap - 1]
            gap -= 1
        values[gap] = key


if __name__ == "__main__":
    run(insertion_sort)
