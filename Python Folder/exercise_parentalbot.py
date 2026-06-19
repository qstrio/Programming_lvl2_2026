# parent bot that asks 4 questions
# author: sarah wang
# march 11 2026

parent_questions = [
    "Did you eat? ",
    "Did you study? ",
    "Did you do your laundry? ",
    "Did you call grandma? ",
]

points = 0

for question in parent_questions:
    answer = input(question).lower().strip()
    if answer == "yes":
        points += 1

if points >= 3:
    print("Good!")
elif points >= 1:
    print("Ok.")
else:
    print("I'm coming over.")
