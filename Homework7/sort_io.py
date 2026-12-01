import sys
from pathlib import Path


def read_values(filename):
    values = []
    with open(filename, encoding="utf-8-sig") as source:
        for number, line in enumerate(source, start=1):
            try:
                values.append(int(line))
            except ValueError:
                raise ValueError(f"line {number} must contain one integer") from None
    return values


def run(algorithm):
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: python {Path(sys.argv[0]).name} INPUT_FILE")
    try:
        values = read_values(sys.argv[1])
        print("Input values:", values)
        algorithm(values)
        print("Sorted values:", values)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Error: {error}")
