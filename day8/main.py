from math import sqrt, ceil

def readInput():
    with open("input.txt") as fin:
        seed = fin.readline().strip().split(": ")[-1]
        start = int(fin.readline().strip().split(": ")[-1])
        size = int(fin.readline().strip().split(": ")[-1])
        return seed, start, size

def extendPassword(seed: str, step: int):
    sub = seed[step - 1:2 * step - 1]
    sub = sub[::-1]
    return f"{seed}{sub}"

##### I DON'T NEED ANY OF THIS I HAVE TO DO THE FOR LOOP ANYWAY

# length after n steps = seedlen + n(n+1) / 2 = n^2 / 2 + n / 2 + seedlen 
# solve: n^2 / 2 + n / 2 + seedlen = start + size - 1
# (-1 / 2 ± sqrt(1 / 4 - 4 * 1/2 * (seedlen - start - size + 1))) / (2 * 1 / 2)
# -1 / 2 ± sqrt(1 / 4 - 2 * (seedlen - start - size + 1))
# -1 / 2 ± 1 / 2 * sqrt(1 - 8 * (seedlen - start - size + 1))
# (sqrt(1 - 8 * (seedlen - start - size + 1)) - 1) / 2

def getSteps(seed: str, start: int, size: int):
    c = len(seed) - start - size + 1
    root = sqrt(1 - 8 * c)
    return ceil(root) // 2

def getPassword(seed: str, start: int, size: int):
    steps = getSteps(seed, start, size)
    for step in range(steps):
        seed = extendPassword(seed, step + 1)
    return seed[start - 1:start + size - 1]

if __name__ == "__main__":
    seed, start, size = readInput()
    print(getPassword(seed, start, size))