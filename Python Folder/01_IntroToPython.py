# Intro to Python - Input, Output, Variables
# Author: Sarah
# 4 February 2026

import random
import time

# Write a bot that learns name and says hi


def type_response(phrase):
    for letter in phrase:
        print(letter, end="")
        time.sleep(0.01)


type_response("there was no possibility of going for a walk that day.")


# 1. Introduce ourselves
print("Hello. I am a bot. 🤖")
print("I am going to get to know you.")

# 1a. Tell a joke to the user.
print("Why was the mushroom so good at dating?")

print("Because he was a fun guy!")

print(
    "The joke is funny because mushrooms are members of the kingdom Fungi (which sounds like 'fun guy')."
)

# 2. Ask for the user's name

user_name = input("So, what's your name? ")
# 3. Use their name to greet them

username_comments = [
    f"It's nice to meet you, {user_name}!",
    f"{user_name} is a wonderful name!",
    f"Hello, {user_name}!",
]
print(random.choice(username_comments))

# 4. Ask the user what their fave book is
fave_book = input("What's your favourite book?")

# 5. Make a comment about the book
# that is not too obviously repetitive
#   a. create a list of possible comments
#   b. choose a random comment from the list
#   c. print the randomly chosen comment

book_comments = [
    f"{fave_book} is an interesting choice...",
    f"I've read {fave_book} before!",
    f"{fave_book} is a controversial one, but I invite the discussion about it.",
    f"I'm going to add {fave_book} to my list!",
]

book_comment = random.choice(book_comments)

print(book_comment)

# 6. Ask what their favourite food is

fave_food = input("What's your favourite food?")

food_comments = [
    "I love that cuisine!",
    f"I'm sure {fave_food} is delicious, but I'm allergic..."
    "...Sorry, is that even a real food?"
    f"{fave_food} is my favourite as well!",
    f"My older sister Eliza loves {fave_food}!",
]

food_comment = random.choice(food_comments)

print(food_comment)

# 7. Ask them what their favourite subject is

print("Hmm...")

fave_subject = input("What's your favourite school subject? Type it here: ")
subject_comments = [
    "Really? That's a unique choice!",
    "Wow, you must be very smart!",
    "Hmm, I have conflicting feelings about that...",
]

programming_comments = [
    "That's my favourite subject, too!",
    "I'm honoured!",
    "Oh, could you please code a friend for me? I'm lonely in here...",
]

if fave_subject == "programming":
    print(random.choice(programming_comments))
else:
    print(random.choice(subject_comments))

# 8. ask the user how they are doing

user_feeling = input("How are you today? ")

if user_feeling == "good":
    print("That's great!")
elif user_feeling == "bad":
    print("Oh no...")
else:
    else_comments = [
        "I see.",
        f"I don't know what {user_feeling} means.",
        "Thanks for sharing with me.",
    ]
    print(random.choice(else_comments))
