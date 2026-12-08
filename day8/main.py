from math import sqrt, ceil

def readInput():
    with open("input.txt") as fin:
        seed = fin.readline().strip().split(": ")[-1]
        start = int(fin.readline().strip().split(": ")[-1]) + 100000000000000
        size = int(fin.readline().strip().split(": ")[-1])
        return seed, start, size

def extendPassword(fixed: str, ext: str):
    step = len(ext)
    sub = seed[step - 1:2 * step - 1]
    sub = sub[::-1]
    return f"{seed}{sub}"

def getSteps(seed: int, ind: int):
    c = seed - ind - 1
    root = sqrt(max(1 - 8 * c, 0))
    return ceil(root) // 2

def reduceChar(seed: int, ind: int):
    while ind >= seed:
        steps = getSteps(seed, ind)
        extendBase = seed + steps * (steps - 1) // 2
        offset = ind - extendBase
        ind = 2 * steps - offset - 2
    return ind

def getPassword(seed: str, start: int, size: int):
    password = ""
    for ind in range(start - 1, start + size - 1):
        ind = reduceChar(len(seed), ind)
        password += seed[ind]
    return password

if __name__ == "__main__":
    seed, start, size = readInput()
    print(getPassword(seed, start, size))