scores = [3, 8, 9, 8, 2]
mystery = 0
for score in scores:
    if score >= mystery:
        mystery = score
print(mystery)

some_list = ["🍊", "🍌", "🍎"]

print("orange" in some_list)


def some_recursive_function(num: int):
    if num > 0:
        some_recursive_function(num - 1)
        print(num)
    else:
        print(num)


def outer():
    x = 10

    def inner():
        return x + 5

    return inner()


def mystery(n):
    if n <= 0:
        return ""
    else:
        return mystery(n - 1) + str(n)


print(mystery(4))


print(outer())
