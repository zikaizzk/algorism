import sys
from array import array


def longest_ski_run(rows, columns, heights):
    # The number of a cell is row * columns + column.
    order = sorted(range(len(heights)), key=heights.__getitem__)
    steps = array('I', [0]) * len(heights)
    longest = 0
    for cell in order:
        row, col = divmod(cell, columns)
        first_col = max(0, col - 1)
        last_col = min(columns - 1, col + 1)
        best = 0
        for near_row in range(max(0, row - 1), min(rows, row + 2)):
            start = near_row * columns
            for neighbor in range(start + first_col, start + last_col + 1):
                if heights[neighbor] < heights[cell]:
                    best = max(best, 1 + steps[neighbor])
        steps[cell] = best
        longest = max(longest, best)
    return longest


def solve(source):
    rows = int(source.readline())
    columns = int(source.readline())
    heights = []
    for _ in range(rows):
        row = list(map(int, source.readline().split()))
        if len(row) != columns:
            raise ValueError(f"expected {columns} altitudes in each row")
        heights.extend(row)
    return longest_ski_run(rows, columns, heights)


def main():
    if len(sys.argv) > 2:
        raise SystemExit("Usage: python3 ski.py [input_file]")
    try:
        if len(sys.argv) == 2:
            with open(sys.argv[1], encoding="utf-8-sig") as source:
                answer = solve(source)
        else:
            answer = solve(sys.stdin)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Error: {error}")
    print(answer)


if __name__ == "__main__":
    main()
