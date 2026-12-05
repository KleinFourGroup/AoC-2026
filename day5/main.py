from typing import Callable
from functools import reduce

def append(display: int, toAppend: int):
    return int(f"{display}{toAppend}")

def multiply(display: int, toMul: int):
    return display * toMul

def divide(display: int, divisor: int):
    return display // divisor

def replace(display: int, old: int, new: int):
    return int(str(display).replace(str(old), str(new)))

def octal(display: int):
    return int(oct(display)[2:])

def backspace(display: int):
    cut = str(display)[:-1]
    return 0 if cut == "" else int(cut)

def getButton(button: str):
    if button == "bksp":
        return backspace
    elif button == "oct":
        return octal
    elif button[0] == "*":
        num = int(button[1:])
        def func(display: int):
            return multiply(display, num)
        return func
    elif button[0] == "/":
        num = int(button[1:])
        def func(display: int):
            return divide(display, num)
        return func
    elif button.count("->") == 1:
        nums = button.split("->")
        old = int(nums[0])
        new = int(nums[1])
        def func(display: int):
            return replace(display, old, new)
        return func
    else:
        num = int(button)
        def func(display: int):
            return append(display, num)
        return func

def getButtons(spec: str):
    buttons: list[Callable[[int], int]] = []
    for button in spec.split():
        buttons.append(getButton(button[1:-1]))
    return buttons

def generateNext(nums: set[int], buttons: list[Callable[[int], int]]):
    nextNums: set[int] = set()
    for num in nums:
        for button in buttons:
            nextNums.add(button(num))
    return nextNums

def generate(buttons: list[Callable[[int], int]]):
    nums: set[int] = set([0])
    count = 0
    while len(nums) > count:
        count = len(nums)
        outcomes: set[int] = set()
        for num in nums:
            for button in buttons:
                candidate = button(num)
                if len(str(candidate)) <= 4:
                    outcomes.add(candidate)
        nums = nums.union(outcomes)
    return nums

if __name__ == "__main__":
    with open("input.txt") as fin:
        spec = fin.read().strip()
        buttons = getButtons(spec)
        possibilities = generate(buttons)
        sum = 0
        for num in possibilities:
            sum += num
        print(sum)