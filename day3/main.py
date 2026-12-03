TEST = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
TEST = TEST.strip().splitlines()

def parseInput():
    rawTrees: list[list[bool]] = []
    with open("input.txt") as fin:
        for line in fin: # TEST:
            rawTrees.append([])
            for ch in line:
                if ch == "#":
                    rawTrees[-1].append(True)
                else:
                    rawTrees[-1].append(False)
    treeList: list[tuple[int, int]] = []
    for row in range(len(rawTrees)):
        for col in range(len(rawTrees[row])):
            if rawTrees[row][col]:
                treeList.append((row, col))

    return rawTrees, treeList

def countSquares(trees: list[list[bool]], treeList: list[tuple[int, int]]):
    count = 0
    for ind1 in range(len(treeList) - 1):
        for ind2 in range(ind1 + 1, len(treeList)):
            row1, col1 = treeList[ind1]
            row2, col2 = treeList[ind2]
            if col2 > col1 and row2 >= row1:
                dx = col2 - col1
                dy = row2 - row1
                row3 = row1 + dx
                col3 = col1 - dy
                row4 = row1 + dx + dy
                col4 = col1 + dx - dy
                if row4 < len(trees) and col3 >= 0 and trees[row3][col3] and trees[row4][col4]:
                    count += 1
    return count



if __name__ == "__main__":
    trees, treeList = parseInput()
    count = countSquares(trees, treeList)
    print(count)