from functools import reduce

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

if __name__ == "__main__":
    edges = buildGraph()
    corners = getCorners(edges)
    center = cornerWalk(edges, corners)
    print(center)