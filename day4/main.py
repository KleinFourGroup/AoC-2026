def checkSize(barcode: str, size: int):
    for offset in range(size):
        color: str | None = None
        for ind in range(offset, len(barcode), size):
            ch = barcode[ind]
            if not ch == "?":
                if color is None:
                    color = ch
                elif not color == ch:
                    return False
    return True

def getMinimum(barcode: str):
    for size in range(1, len(barcode)):
        if checkSize(barcode, size):
            return size
    return len(barcode)

if __name__ == "__main__":
    with open("input.txt") as fin:
        buffer = []
        for code in fin:
            buffer.append(code.strip())
        barcode = "".join(buffer)
        print(getMinimum(barcode))