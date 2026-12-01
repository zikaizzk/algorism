import argparse
import sys
from pathlib import Path


def read_roster(rows):
    names = []
    ids = {}
    for row in rows:
        name = row.split(maxsplit=1)[0]
        if name in ids:
            raise ValueError(f"Duplicate person name '{name}' in the same group.")
        ids[name] = len(names)
        names.append(name)
    return names, ids


def read_choices(row, other_ids):
    person, *choices = row.split()
    if len(choices) != len(other_ids):
        raise ValueError(
            f"{person} lists {len(choices)} preferences. Expected {len(other_ids)}."
        )
    seen = set()
    ids = []
    for name in choices:
        if name not in other_ids:
            raise ValueError(f"{person} lists '{name}', who is not in the opposite group.")
        if name in seen:
            raise ValueError(f"{person} lists '{name}' more than once.")
        seen.add(name)
        ids.append(other_ids[name])
    return ids


def parse_input(text, allow_shared_names=False):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines or not lines[0].lstrip("+").isdecimal():
        raise ValueError("The first non-blank line must be a positive integer.")
    try:
        n = int(lines[0])
    except ValueError:
        raise ValueError("The first non-blank line must be a positive integer.") from None
    if n < 1:
        raise ValueError("The number of men and women must be positive.")
    if len(lines) - 1 != 2 * n:
        raise ValueError(f"Expected {2 * n} person lines for n={n}, found {len(lines) - 1}.")

    men_rows = lines[1:n + 1]
    women_rows = lines[n + 1:]
    men, man_ids = read_roster(men_rows)
    women, woman_ids = read_roster(women_rows)
    if not allow_shared_names:
        for name in men:
            if name in woman_ids:
                raise ValueError(f"Duplicate person name '{name}' across the two groups.")

    preferences = [read_choices(row, woman_ids) for row in men_rows]
    rankings = []
    for row in women_rows:
        ranks = [0] * n
        for rank, man in enumerate(read_choices(row, man_ids)):
            ranks[man] = rank
        rankings.append(ranks)
    return men, women, preferences, rankings


def gale_shapley(preferences, rankings):
    n = len(preferences)
    free_men = list(range(n))
    next_choice = [0] * n
    partner = [None] * n

    while free_men:
        man = free_men.pop()
        woman = preferences[man][next_choice[man]]
        next_choice[man] += 1
        current = partner[woman]
        if current is None:
            partner[woman] = man
        elif rankings[woman][man] < rankings[woman][current]:
            partner[woman] = man
            free_men.append(current)
        else:
            free_men.append(man)
    return partner


def main():
    parser = argparse.ArgumentParser(description="Find a men-proposing stable matching.")
    parser.add_argument("file", type=Path)
    parser.add_argument(
        "--allow-shared-names", action="store_true",
        help="allow the same name once in each group for the supplied 100/1000 cases",
    )
    args = parser.parse_args()
    try:
        text = args.file.read_text(encoding="utf-8-sig")
        men, women, preferences, rankings = parse_input(text, args.allow_shared_names)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print("Input:")
    print(text, end="" if text.endswith("\n") else "\n")
    print("Matching:")
    partner = gale_shapley(preferences, rankings)
    for woman, name in enumerate(women):
        print(men[partner[woman]], name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
