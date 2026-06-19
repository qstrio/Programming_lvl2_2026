# List and Loops Example
# Author: Ubial
# 19 February
import random

# Obnoxious bot that asks a whole bunch of questions

questions = [
    "Have you ever considered that your entire personality is just a byproduct of trauma you haven't processed yet?",
    "Do you ever wonder if the people who love you would still love you if you stopped being useful to them?",
    "If you had to justify your existence to the universe in one sentence, what would you say — and do you think it would be enough?",
    "Have you ever thought about how statistically unlikely it is that you, specifically, ended up with the opinions you have?",
    "Do you think free will is real, or are you just going to keep pretending it is because the alternative is too depressing?",
    "When was the last time you did something that wasn't, at its core, motivated by ego?",
    "Have you ever considered that your taste in music is literally just an accident of where you grew up?",
    "Do you think the version of you that exists in other people's memories is more real than the version you think you are?",
    "If nobody remembered you after you died, would your life have still mattered — and why does your answer change when it's *your* life?",
    "Do you ever worry that the things you think make you interesting are the exact same things everyone else thinks make *them* interesting?",
    "Have you ever genuinely sat with the idea that consciousness might just be the universe's way of suffering self-awareness?",
    "Do you think you'd be a good person if being a good person wasn't socially rewarded?",
]

# For every question in the list of questions
for question in questions:
    # Ask the user a question
    print(question)
    # Get the user to answer
    user_answer = input().lower().strip("!.,?")
    # Brush them off
    print(random.choice(["Oh, okay.", "Yeah, sure.", "That's nice.", "Amazing."]))


# Ask the user a question
# Get the user to answer
