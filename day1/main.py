from functools import reduce

def getLabelCounts():
    counts = {}
    with open("input.txt") as fin:
        for line in fin:
            id = int(line)
            if not id in counts:
                counts[id] = 0
            counts[id] += 1
    return counts

def sortCounts(counts: dict[int, int]):
    ids = list(counts.keys())
    ids.sort(key = lambda id: counts[id], reverse = True)

    return ids

if __name__ == "__main__":
    counts = getLabelCounts()
    maxids = sortCounts(counts)[:3]
    minids = sortCounts(counts)[-3:]

    def mul(id, curr):
        return id * curr

    print(reduce(mul, maxids))
    print(reduce(mul, minids))