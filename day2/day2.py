def find_repeating_pattern(n):
    s = str(n)
    length = len(s)

    # Le nombre doit avoir un nombre pair de chiffres
    if length % 2 != 0:
        return None

    # Vérifier si la première moitié == la deuxième moitié
    mid = length // 2
    pattern = s[:mid]
    if pattern == s[mid:]:
        return pattern
    return None


def part1():
    # read input file
    with open("day2/input.txt", "r") as file:
        lines = file.readlines()

    # Split all renge to have a list of all range
    # Each range are sparated by a comma

    ranges = lines[0].strip().split(",")

    all_matches = []

    for r in ranges:
        bounds = r.split("-")
        low = int(bounds[0])
        high = int(bounds[1])

        matches = []
        for num in range(low, high + 1):
            pattern = find_repeating_pattern(num)
            if pattern:
                matches.append((num, pattern))
                all_matches.append(num)

    print(f"All numbers with repeating patterns: {all_matches}")

    print(f"Sum of all id with repeating patterns: {sum(all_matches)}")


def find_repeating_pattern_v2(n):
    s = str(n)
    length = len(s)

    # Essayer tous les patterns possibles (du plus court au plus long)
    for pattern_len in range(1, length // 2 + 1):
        if length % pattern_len == 0:
            pattern = s[:pattern_len]
            repetitions = length // pattern_len
            # Le pattern doit se répéter au moins 2 fois
            if repetitions >= 2 and pattern * repetitions == s:
                return pattern
    return None


def part2():
    # read input file
    with open("day2/input.txt", "r") as file:
        lines = file.readlines()

    # Split all renge to have a list of all range
    # Each range are sparated by a comma

    ranges = lines[0].strip().split(",")

    all_matches = []

    for r in ranges:
        bounds = r.split("-")
        low = int(bounds[0])
        high = int(bounds[1])

        matches = []
        for num in range(low, high + 1):
            pattern = find_repeating_pattern_v2(num)
            if pattern:
                matches.append((num, pattern))
                all_matches.append(num)

    print(f"All numbers with repeating patterns (v2): {all_matches}")

    print(f"Sum of all id with repeating patterns (v2): {sum(all_matches)}")


if __name__ == "__main__":
    # part1()
    part2()
