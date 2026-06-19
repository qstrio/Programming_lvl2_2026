# hobbies bot
# author: sarah wang
# march 11 2026


print("Please enter hobbies, separated by spaces.")
input_one = input("Person 1: ")
input_two = input("Person 2: ")

hobbies_one = input_one.lower().strip().split(" ")
hobbies_two = input_two.lower().strip().split(" ")

common_hobbies = 0

for hobby in hobbies_one:
    if hobby in hobbies_two:
        common_hobbies += 1

print(f"You have {common_hobbies} hobbies in common!")
