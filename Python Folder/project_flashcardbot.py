# FlashCard Bot
# Author: Sarah
# 19 February 2026


# Ask the user a set of questions
# Give them an oppportunity to answer
# Given them feedback for each question, and for all questions they answered

# Ask the user a question
# Get their answer

player_score = 0
print("This is the science flashcard quiz!")
print("Question one: ")

biology_response = input(
    "In a dehydration synthesis reaction, what molecule is removed to form a bond? Enter it here: "
)
biology_answers = ["water", "h2o"]
# If their answer is correct
if biology_response.lower().strip(" ") in biology_answers:
    # Tell them they got it right
    print("You got it correct!")
    print(
        "In a dehydration synthesis reaction, a water molecule is removed to form a covalent bond."
    )
    player_score += 1
# Else if they got it wrong
else:
    print("That's incorrect, sorry.")
    # Tell them what the answer is
    print("The correct molecule is water, or H2O.")

print("Question two: ")
physics_response = input(
    "Which law of Newton does the equation F = ma pertain to? Enter it here: "
)
physics_answers = [
    "second law",
    "newton's second law",
    "newtons second law",
    "the second one",
    "2",
    "two",
    "the second",
    "second",
    "number two",
]
if physics_response.lower() in physics_answers:
    print("You got it correct!")
    print(
        "The acceleration of an object is directly proportional to the force applied on it, and inversely proportional to the object's mass."
    )
    player_score += 1
else:
    print("That's incorrect, sorry.")
    print("The correct answer is Newton's Second Law.")
    print(
        "The force is directly proportional to the product of the mass and acceleration of an object."
    )

print("Question three: ")
chemistry_response = input(
    "Which of the gases Nitrogen, Xenon, and Helium are diatomic? Enter your answer here: "
)
chemistry_answers = ["nitrogen", "n", "n2", "nitrogen gas", "1", "the first one"]

if chemistry_response.lower() in chemistry_answers:
    print("You got it correct!")
    print(
        "The diatomic gases are Hydrogen, Nitrogen, Fluorine, Oxygen, Iodine, Chlorine, and Bromine."
    )
    player_score += 1
else:
    print("Sorry, that's incorrect.")
    print(
        "The diatomic gases are Hydrogen, Nitrogen, Fluorine, Oxygen, Iodine, Chlorine, and Bromine."
    )

print(f"You got {player_score} questions correct out of 3!")


# Parallel Lists Version

bot_questions = [
    "What's 3x4? ",
    "Is our sun a star? (yes/no) ",
    "In what year was wordle released? ",
]
correct_answers = ["12", "yes", "2021"]

for idx, question in enumerate(bot_questions):
    print(f"Question number {int(idx) + 1}: ")
    user_answer = input(question)
    if user_answer == (correct_answers[idx]):
        print("You got it correct!")
    else:
        print("You got it wrong!")
        print(f"The correct answer is {correct_answers[idx]}")
