from sort_io import run


BASE = 10


def counting_pass(values, place):
    counts = [0] * BASE
    for value in values:
        digit = (value // place) % BASE
        counts[digit] += 1

    for digit in range(1, BASE):
        counts[digit] += counts[digit - 1]

    result = [0] * len(values)
    # The last value with this digit gets the last open slot for the digit.
    for value in reversed(values):
        digit = (value // place) % BASE
        counts[digit] -= 1
        result[counts[digit]] = value
    values[:] = result


def radix_sort(values):
    if any(value < 0 for value in values):
        raise ValueError("radix sort requires non-negative integers")
    largest = max(values, default=0)
    place = 1
    while place <= largest:
        counting_pass(values, place)
        place *= BASE


if __name__ == "__main__":
    run(radix_sort)
