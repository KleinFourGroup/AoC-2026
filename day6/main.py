from functools import reduce
from math import sqrt

def buildGraph():
    edges: dict[int, set[int]] = {}
    with open("input.txt") as fin:
        for line in fin:
            ends = line.split("-")
            source = int(ends[0])
            sinks = map(int, ends[1].split(","))
            for sink in sinks:
                if not source in edges:
                    edges[source] = set()
                if not sink in edges:
                    edges[sink] = set()
                edges[source].add(sink)
                edges[sink].add(source)
    return edges

def getCorners(edges: dict[int, set[int]]):
    vertices = list(edges.keys())
    vertices.sort(key = lambda n: len(edges[n]))
    corners = vertices[:4]
    return corners

# assumes frontier is a subset of visited
def advanceWalk(edges: dict[int, set[int]], visited: set[int], frontier: set[int]):
    nextFrontier: set[int] = set()
    for vertex in frontier:
        for candidate in edges[vertex]:
            if not candidate in visited:
                nextFrontier.add(candidate)
    return nextFrontier

def cornerWalk(edges: dict[int, set[int]], corners: list[int]):
    visited = [set([corner]) for corner in corners]
    frontiers = [set([corner]) for corner in corners]

    def intersect(left: set[int], right: set[int]):
        return left.intersection(right)

    while True:
        for ind in range(len(corners)):
            nextFrontier = advanceWalk(edges, visited[ind], frontiers[ind])
            visited[ind] = visited[ind].union(nextFrontier)
            frontiers[ind] = nextFrontier
            if len(nextFrontier) == 0:
                return -1
        
        intersection = reduce(intersect, frontiers)

        if len(intersection) == 1:
            return intersection.pop()
        elif len(intersection) > 1:
            return -1

def getDistance(edges: dict[int, set[int]], source: int, sink: int):
    visited = set([source])
    frontier = set([source])
    dist = 0

    while len(frontier) > 0:
        nextFrontier = advanceWalk(edges, visited, frontier)
        visited = visited.union(nextFrontier)
        frontier = nextFrontier
        dist += 1

        if sink in frontier:
            return dist

    return -1

def getAdjacents(coord: tuple[int, int], radius: int):
    adjacents: set[tuple[int, int]] = set()
    row, col = coord
    for i in range(radius + 1):
        j = radius - i
        adjacents.add((row + i, col + j))
        adjacents.add((row + i, col - j))
        adjacents.add((row - i, col + j))
        adjacents.add((row - i, col - j))
    return adjacents

def triangulate(edges: dict[int, set[int]], fixeds: dict[int, tuple[int, int]], vertex: int):
    dists = {i:getDistance(edges, i, vertex) for i in fixeds}
    adjs = [getAdjacents(fixeds[i], dists[i]) for i in fixeds]
    options = reduce(lambda left, right: left.intersection(right), adjs)
    return options

def fitGrid(edges: dict[int, set[int]], corners: list[int]):
    fixeds = {1:(47, 30), 2:(29, 59), 3:(56, 35)}
    while True:
        for vertex in edges:
            if not vertex in fixeds:
                candidates = triangulate(edges, fixeds, vertex)
                if len(candidates) == 1:
                    fixeds[vertex] = candidates.pop()
                    break

        options = triangulate(edges, fixeds, 2026)

        print(f"{len(fixeds)}: {len(options)}")
        if len(options) == 1:
            print(options.pop())
            break

if __name__ == "__main__":
    edges = buildGraph()
    corners = getCorners(edges)
    fitGrid(edges, corners)
