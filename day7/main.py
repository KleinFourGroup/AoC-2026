from typing import Literal

def readInput():
    defs: dict[str, tuple[Literal["SET"], int, int] | tuple[Literal["ADD"], str, int, int] | tuple[Literal["MID"], str, str]] = {}
    with open("input.txt") as fin:
        for line in fin:
            line = line.strip()
            if line.find(" is at ") >= 0:
                comps = line.split(" is at ")
                location = comps[0]
                coord = comps[1].split(",")
                defs[location] = ("SET", int(coord[0]), int(coord[1]))
            elif line.find(" is between ") >= 0:
                comps = line.split(" is between ")
                location = comps[0]
                points = comps[1].split(" and ")
                defs[location] = ("MID", points[0], points[1])
            else:
                comps = line.split(" is ")
                location = comps[0]
                comps = comps[1].split(" from ")
                coord = comps[0].split(",")
                base = comps[1]
                defs[location] = ("ADD", base, int(coord[0]), int(coord[1]))
    return defs

def getDependencies(defs: dict[str, tuple[Literal["SET"], int, int] | tuple[Literal["ADD"], str, int, int] | tuple[Literal["MID"], str, str]], location: str):
    deps = set([location])
    frontier = set([location])
    graph: dict[str, set[str]] = {location: set()}

    while len(frontier) > 0:
        nextFrontier: set[str] = set()
        for loc in frontier:
            defn = defs[loc]
            if defn[0] == "ADD" and not defn[1] in deps:
                nextFrontier.add(defn[1])
                if not defn[1] in graph:
                    graph[defn[1]] = set()
                graph[defn[1]].add(loc)
            elif defn[0] == "MID":
                if not defn[1] in deps:
                    nextFrontier.add(defn[1])
                    if not defn[1] in graph:
                        graph[defn[1]] = set()
                    graph[defn[1]].add(loc)
                if not defn[2] in deps:
                    nextFrontier.add(defn[2])
                    if not defn[2] in graph:
                        graph[defn[2]] = set()
                    graph[defn[2]].add(loc)
        deps = deps.union(nextFrontier)
        frontier = nextFrontier
    return deps

def getLeaves(defs: dict[str, tuple[Literal["SET"], int, int] | tuple[Literal["ADD"], str, int, int] | tuple[Literal["MID"], str, str]]):
    leaves: dict[str, tuple[int, int]] = {loc: (defs[loc][1], defs[loc][2]) for loc in defs if defs[loc][0] == "SET"} # type: ignore
    return leaves

def applyLeaves(defs: dict[str, tuple[Literal["SET"], int, int] | tuple[Literal["ADD"], str, int, int] | tuple[Literal["MID"], str, str]], leaves: dict[str, tuple[int, int]]):
    count = 0
    newLeaves: dict[str, tuple[int, int]] = {}
    for loc in defs:
        defn = defs[loc]
        if defn[0] == "ADD" and defn[1] in leaves:
            defn = ("SET", defn[2] + leaves[defn[1]][0], defn[3] + leaves[defn[1]][1])
            newLeaves[loc] = (defn[1], defn[2])
            count += 1
            defs[loc] = defn
        elif defn[0] == "MID":
            if defn[1] in leaves and defn[2] in leaves:
                defn = ("SET", (leaves[defn[1]][0] + leaves[defn[2]][0]) // 2, (leaves[defn[1]][1] + leaves[defn[2]][1]) // 2)
                newLeaves[loc] = (defn[1], defn[2])
                count += 1
                defs[loc] = defn
            # elif defn[1] in leaves:
            #     defn = ("ADD", defn[2], leaves[defn[1]][0], leaves[defn[1]][1])
            #     count += 1
            #     defs[loc] = defn
            # elif defn[2] in leaves:
            #     defn = ("ADD", defn[1], leaves[defn[2]][0], leaves[defn[2]][1])
            #     count += 1
            #     defs[loc] = defn
    return count, newLeaves

def calculate(defs: dict[str, tuple[Literal["SET"], int, int] | tuple[Literal["ADD"], str, int, int] | tuple[Literal["MID"], str, str]], location: str):
    definitions = dict(defs)
    leaves = getLeaves(definitions)
    count = len(leaves)
    while count > 0:
        count, newLeaves = applyLeaves(definitions, leaves)
        for loc in newLeaves:
            leaves[loc] = newLeaves[loc]
    print(f"{leaves[location][0]}{leaves[location][1]}")

def fill(defs: dict[str, tuple[Literal["SET"], int, int] | tuple[Literal["ADD"], str, int, int] | tuple[Literal["MID"], str, str]]):
    definitions = dict(defs)
    leaves = getLeaves(definitions)
    count = len(leaves)
    while count > 0:
        count, newLeaves = applyLeaves(definitions, leaves)
        for loc in newLeaves:
            leaves[loc] = newLeaves[loc]
    return definitions

if __name__ == "__main__":
    defs = readInput()
    deps = getDependencies(defs, "SHOVEL")
    definitions = {loc:defs[loc] for loc in deps}
    calculate(definitions, "SHOVEL")

    definitions = fill(defs)
    definitions = {loc:definitions[loc] for loc in definitions if not definitions[loc][0] == "SET"}
    print(len(definitions))