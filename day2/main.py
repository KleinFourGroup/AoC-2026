PATTERN = "roygbv"
OFFSET: dict[str, int] = {}
for i in range(len(PATTERN)):
    OFFSET[PATTERN[i]] = i

def getCounts(program: str):
    counts: dict[str, int] = {ch:0 for ch in PATTERN}
    for ch in program:
        counts[ch] += 1
    return counts

def getAdvance(curr: int, next: str):
    currMod = curr % len(PATTERN)
    wayMod = OFFSET[next]
    inc = (wayMod - currMod + len(PATTERN)) % len(PATTERN) if not wayMod == currMod else len(PATTERN)
    return inc

def advance(curr: int, counts: dict[str, int]):
    best = 0
    waypoint: str | None = None
    for ch in counts.keys():
        if counts[ch] > 0:
            add = getAdvance(curr, ch)
            if add > best:
                best = add
                waypoint = ch
    if best > 0:
        assert(waypoint is not None)
        counts[waypoint] -= 1
    return best

if __name__ == "__main__":
    with open("input.txt") as fin:
        program = fin.readline().strip()
        counts = getCounts(program)
        pos = 0

        inc = advance(pos, counts)
        while inc > 0:
            pos += inc
            inc = advance(pos, counts)

        print(pos)