TEST = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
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
    HEIGHT = len(rawTrees)
    WIDTH = len(rawTrees[0])

    # Only really need one, but I bet I'll need it for part 2 XD
    rowList: dict[int, list[int]] = {}
    colList: dict[int, list[int]] = {}

    for row in range(HEIGHT):
        for col in range(WIDTH):
            if rawTrees[row][col]:
                if not row in rowList:
                    rowList[row] = [col]
                else:
                    rowList[row].append(col)

    for col in range(WIDTH):
        for row in range(HEIGHT):
            if rawTrees[row][col]:
                if not row in colList:
                    colList[row] = [col]
                else:
                    colList[row].append(col)

    return rawTrees, rowList, colList

def countSquares(trees: list[list[bool]], rowList: dict[int, list[int]], colList: dict[int, list[int]]):
    count = 0
    for row in rowList:
        if len(rowList[row]) > 1:
            for ind in range(len(rowList[row]) - 1):
                col = rowList[row][ind]
                for ind2 in range(ind + 1, len(rowList[row])):
                    width = rowList[row][ind2] - col
                    if row + width < len(trees) and trees[row + width][col] and trees[row + width][col + width]:
                        count += 1
    return count


if __name__ == "__main__":
    trees, rowList, colList = parseInput()
    count = countSquares(trees, rowList, colList)
    print(count)