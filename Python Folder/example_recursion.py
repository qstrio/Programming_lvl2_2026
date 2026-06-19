# example recusions
# author: sarah
# 14 april


def factorial(num: int) -> int:
    """calculates a given factorial"""
    if num == 1:
        return 1
    else:
        return num * factorial(num - 1)


def fib(num: int) -> int:
    if num in [1, 2]:
        return 1
    else:
        return fib(num - 1) + fib(num - 2)


print(fib(8))
