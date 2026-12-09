import heapq
import sys


def read_cracks(source, count):
    for _ in range(count):
        arrival, size = map(int, source.readline().split())
        yield arrival, size


def simulate(source):
    count = int(source.readline())
    threshold = int(source.readline())
    drain = int(source.readline())
    arrivals = read_cracks(source, count)
    upcoming = next(arrivals, None)
    heap = []
    time = 0
    open_total = 0
    water = 0
    peak = 0

    while upcoming is not None or heap:
        if not heap:
            next_time = upcoming[0]
            water = max(0, water - (next_time - time) * drain)
            time = next_time

        while upcoming is not None and upcoming[0] == time:
            arrival, size = upcoming
            # Current size is time - (arrival - size). The smallest key leaks most.
            heapq.heappush(heap, arrival - size)
            open_total += size
            upcoming = next(arrivals, None)

        largest_size = time - heapq.heappop(heap)
        open_total -= largest_size
        water = max(0, water + open_total - drain)
        if water >= threshold:
            return "FLOOD", time, water
        peak = max(peak, water)

        # Each remaining crack grows by exactly one before the next time unit.
        open_total += len(heap)
        time += 1

    return "SAFE", peak


def main():
    if len(sys.argv) == 1:
        result = simulate(sys.stdin.buffer)
    elif len(sys.argv) == 2:
        with open(sys.argv[1], "rb") as source:
            result = simulate(source)
    else:
        raise SystemExit("Usage: python flood.py [input-file]")
    print(*result, sep="\n")


if __name__ == "__main__":
    main()
