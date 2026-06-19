# Functions practice
# Author: Sarah
# Apr 7 2026

# Practice creating functions

"""Exercise 1 — Say It Twice
Write a function called say_twice that takes a message as a parameter and prints it two times.
pythonsay_twice("Let's go!")"""
# Let's go!
# Let's go!


def say_twice(phrase):
    print(phrase)
    print(phrase)


say_twice("Let's go!")


"""Exercise 2 — Area Calculator
Write a function called rectangle_area that takes width and height as parameters and prints the area. Then call it
rectangle_area(5, 3)   # 15"""


def rectangle_area(length, width):
    print(length * width)


rectangle_area(5, 3)


"""Exercise 3 — First and Last
Write a function called first_and_last that takes a string and returns a new string made up of only the first and last characters.
pythonresult = first_and_last("hello")
print(result)  # ho



result = first_and_last("Python")
print(result)  # Pn

result = first_and_last("ab")
print(result)  # ab"""


def first_and_last(s):
    print(s[0] + s[-1])


first_and_last("hello")
first_and_last("Python")
first_and_last("ab")
