PATTERN = "roygbv"
OFFSET: dict[str, int] = {}
for i in range(len(PATTERN)):
    OFFSET[PATTERN[i]] = i

def advance(curr: int, next: str):
    currMod = curr % len(PATTERN)
    wayMod = OFFSET[next]
    inc = (wayMod - currMod + len(PATTERN)) % len(PATTERN) if not wayMod == currMod else len(PATTERN)
    return curr + inc

if __name__ == "__main__":
    with open("input.txt") as fin:
        program = fin.readline().strip()
        pos = 0

        for ch in program:
            pos = advance(pos, ch)

        print(pos)