from sort_io import run


def merge_sort(values):
    if len(values) < 2:
        return

    middle = len(values) // 2
    left = values[:middle]
    right = values[middle:]
    merge_sort(left)
    merge_sort(right)

    i = j = write = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            values[write] = left[i]
            i += 1
        else:
            values[write] = right[j]
            j += 1
        write += 1
    values[write:] = left[i:] + right[j:]


if __name__ == "__main__":
    run(merge_sort)
