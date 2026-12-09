import sys


class UnionFind:
    def __init__(self, sites):
        self.parent = {site: site for site in sites}
        self.size = {site: 1 for site in sites}

    def find(self, site):
        while self.parent[site] != site:
            self.parent[site] = self.parent[self.parent[site]]
            site = self.parent[site]
        return site

    def union(self, first, second):
        first = self.find(first)
        second = self.find(second)
        if first == second:
            return False
        if self.size[first] < self.size[second]:
            first, second = second, first
        self.parent[second] = first
        self.size[first] += self.size[second]
        return True


def pave_trails(source):
    sites = source.readline().split()
    if len(sites) == 1:
        return [], 0

    trails = []
    for line in source:
        if line.strip():
            first, second, cost = line.split()
            trails.append((int(cost), first, second, line.rstrip("\r\n")))
    # Python's stable sort preserves input order for equal costs.
    trails.sort(key=lambda trail: trail[0])

    groups = UnionFind(sites)
    chosen = []
    total = 0
    for cost, first, second, original_line in trails:
        if groups.union(first, second):
            chosen.append(original_line)
            total += cost
            if len(chosen) == len(sites) - 1:
                return chosen, total
    return None


def main():
    if len(sys.argv) == 1:
        result = pave_trails(sys.stdin)
    elif len(sys.argv) == 2:
        with open(sys.argv[1], encoding="utf-8-sig") as source:
            result = pave_trails(source)
    else:
        raise SystemExit("Usage: python3 kruskal.py [input_file]")

    if result is None:
        print("Cannot connect all sites")
        return
    chosen, total = result
    print("Trails to pave:")
    for trail in chosen:
        print("  " + trail)
    print(f"Total cost: {total}")


if __name__ == "__main__":
    main()
