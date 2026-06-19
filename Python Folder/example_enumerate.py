# Enumerate
# Author: Anonymous
# 18 February 2026

# An example of the enumerate() function
grocery_list = ["oranges", "playstation", "apples"]
# indices          0             1           2
quantities = [10, 1, 5]

# Quantity of oranges
print(quantities[0])  # 10
print(quantities[1])  # 1
print(quantities[2])  # 5
print(quantities[-1])  # 5

# Iterate through the list of groceries
for item in grocery_list:
    print(f"* {item}")

# Iterate through the list of groceries using enumerate()
for idx, item in enumerate(grocery_list):
    print(f"The item is {item} and it is in index number {idx}.")
    print(f"We need {quantities[idx]} of the item.")
