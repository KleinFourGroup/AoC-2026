from fractions import Fraction

def readInput():
    eqns: list[tuple[list[int], int, list[str]]] = []
    with open("input.txt") as fin:
        for line in fin:
            line = line.strip()
            if line.find(" is at ") >= 0:
                comps = line.split(" is at ")
                location = comps[0]
                coord = comps[1].split(",")
                eqnX = ([1], int(coord[0]), [f"{location}-X"])
                eqnY = ([1], int(coord[1]), [f"{location}-Y"])
                eqns.append(eqnX)
                eqns.append(eqnY)
            elif line.find(" is between ") >= 0:
                comps = line.split(" is between ")
                location = comps[0]
                points = comps[1].split(" and ")
                eqnX = ([2, -1, -1], 0, [f"{location}-X", f"{points[0]}-X", f"{points[1]}-X"])
                eqnY = ([2, -1, -1], 0, [f"{location}-Y", f"{points[0]}-Y", f"{points[1]}-Y"])
                eqns.append(eqnX)
                eqns.append(eqnY)
            else:
                comps = line.split(" is ")
                location = comps[0]
                comps = comps[1].split(" from ")
                coord = comps[0].split(",")
                base = comps[1]
                eqnX = ([1, -1], int(coord[0]), [f"{location}-X", f"{base}-X"])
                eqnY = ([1, -1], int(coord[1]), [f"{location}-Y", f"{base}-Y"])
                eqns.append(eqnX)
                eqns.append(eqnY)
    return eqns

def substitute(eqns: list[tuple[list[int], int, list[str]]], variables: list[str], vals: list[int]):
    newEqns: list[tuple[list[int], int, list[str]]] = []
    for eqn in eqns:
        coefs, value, symbs = eqn
        toRemove: list[int] = []
        toSub = 0
        for ind in range(len(symbs)):
            var = symbs[ind]
            if var in variables:
                val = vals[variables.index(var)]
                coef = coefs[ind]
                toRemove.append(ind)
                toSub += coef * val
        newEqn = ([coefs[i] for i in range(len(coefs)) if not i in toRemove], value - toSub, [symbs[i] for i in range(len(symbs)) if not i in toRemove])
        if len(newEqn[0]) > 0:
            newEqns.append(newEqn)
    return newEqns

def getValues(eqns: list[tuple[list[int], int, list[str]]]):
    variables: list[str] = []
    vals: list[int] = []
    for eqn in eqns:
        coefs, value, symbs = eqn
        if len(coefs) == 1:
            variables.append(symbs[0])
            vals.append(value // coefs[0])
    return (variables, vals)

def simplify(eqns: list[tuple[list[int], int, list[str]]]):
    variables, values = getValues(eqns)
    while True:
        eqns = substitute(eqns, variables, values)
        newVars, newVals = getValues(eqns)
        if len(newVars) == 0:
            return variables, values, eqns
        else:
            variables.extend(newVars)
            values.extend(newVals)

def toMatrix(eqns: list[tuple[list[int], int, list[str]]]):
    varSet: set[str] = set()
    for eqn in eqns:
        for var in eqn[2]:
            varSet.add(var)
    variables = list(varSet)
    matrix: list[list[Fraction]] = []
    for eqn in eqns:
        row = [Fraction(0) for i in range(len(variables) + 1)]
        coefs, value, symbs = eqn
        for ind in range(len(symbs)):
            coef = coefs[ind]
            symb = symbs[ind]
            loc = variables.index(symb)
            row[loc] = Fraction(coef)
        row[-1] = Fraction(value)
        matrix.append(row)
    return matrix, variables

def getNonzeroRow(matrix: list[list[Fraction]], startRow: int, col: int):
    for row in range(startRow, len(matrix)):
        if not matrix[row][col].numerator == 0:
            return row
    return -1

def swapRow(matrix: list[list[Fraction]], row1: int, row2: int):
    tmp = matrix[row1]
    matrix[row1] = matrix[row2]
    matrix[row2] = tmp

def addRow(matrix: list[list[Fraction]], row1: int, row2: int, factor: Fraction, startCol: int = 0):
    for ind in range(startCol, len(matrix[row2])):
        if not matrix[row1][ind].numerator == 0:
            matrix[row2][ind] += matrix[row1][ind] * factor

def mulRow(matrix: list[list[Fraction]], row: int, factor: Fraction, startCol: int = 0):
    for ind in range(startCol, len(matrix[row])):
        if not matrix[row][ind].numerator == 0:
            matrix[row][ind] *= factor

def gaussian(matrix: list[list[Fraction]]):
    fixRow = 0
    fixCol = 0

    while fixCol < len(matrix[0]) - 1:
        firstNonzero = getNonzeroRow(matrix, fixRow, fixCol)
        if firstNonzero >= 0:
            swapRow(matrix, fixRow, firstNonzero)
            diag = matrix[fixRow][fixCol]
            mulRow(matrix, fixRow, 1 / diag, fixCol)
            for row in range(len(matrix)):
                if not row == fixRow:
                    coef = matrix[row][fixCol]
                    if not coef.numerator == 0:
                        addRow(matrix, fixRow, row, -coef, fixCol)
            fixRow += 1
        fixCol += 1

def getDefiniteValues(matrix: list[list[Fraction]], variables: list[str]):
    vals: dict[str, Fraction] = {}
    for row in matrix:
        cand: int | None = None
        for ind in range(len(variables)):
            if not row[ind] == Fraction(0):
                if cand is None:
                    cand = ind
                else:
                    cand = None
                    break
        if not cand is None:
            vals[variables[cand]] = row[-1]
    return vals

if __name__ == "__main__":
    eqns = readInput()
    variables, values, reducedEqn = simplify(eqns)
    valDict = {variables[i]:values[i] for i in range(len(variables))}
    print(f"{valDict["SHOVEL-X"]},{valDict["SHOVEL-Y"]}")
    matrix, varNames = toMatrix(reducedEqn)
    gaussian(matrix)
    vals = getDefiniteValues(matrix, varNames)
    print(f"{vals["X-X"]},{vals["X-Y"]}")
