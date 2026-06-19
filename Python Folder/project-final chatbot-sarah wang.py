# Project - Final Chatbot
# Author: Sarah Wang
# 23 February

import random
import time

# Tells a story! Branching outcomes. Like a "choose your own adventure" book!

# This code is an abomination of nature. There are definitely easier ways to do this. Sorry.

print("Hello, this is story bot!")
time.sleep(1)
print(
    "I am going to tell you a story. By making choices in the story, you affect the outcome!"
)
time.sleep(1)
player_name = input("Our main character needs a name. Enter your name here: ")
name_responses = [
    f"{player_name}? That's an interesting name. Welcome!",
    f"Hello, {player_name}!",
    f"{player_name}, welcome to story bot!",
]
time.sleep(1)
print(random.choice(name_responses))
print("Now, onto the story!")


def repeat_story():
    if input("Do you want to play again? (yes/no): ").strip("!").lower() == "yes":
        print("\n" * 20)
        school_story()
    else:
        print("See you next time!")
        quit()


def school_story():
    player_attendance = input(
        "You are a student at SLSS. The bell rings! Do you go to class? (yes/no): "
    )

    if player_attendance.lower().strip(" ").strip("!") == "yes":
        time.sleep(1)
        print("You choose to go to class.")
        teachers = ["Mr. Clements", "Ms. Matsuo", "Ms. Descary", "Mr. Rally"]
        player_teacher = random.choice(teachers)
        time.sleep(1)
        print(f"Your teacher is {player_teacher}.")
        time.sleep(1)
        print(f"Suddenly, {player_teacher} calls on you!")
        teacher_questions = [
            "What substance is H2O?",
            "Are dogs living things?",
            "What is 5+10?",
        ]
        teacher_answers = ["water", "yes", "15"]
        question_index = random.randint(0, 2)
        print(f"They ask: {player_name}, {teacher_questions[question_index]}")
        time.sleep(1)
        player_answer = input("Quick, come up with an answer! Enter it here: ")
        if (
            player_answer.lower().strip(" ").strip("!")
            == teacher_answers[question_index]
        ):
            print("You get the question correct!")
            time.sleep(2)
            print("...You sense a heavenly gaze upon you.")
            time.sleep(1)
            print("It is the ghost of Albert Einstein.")
            time.sleep(2)
            print("Sensing your worthiness, he imbues you with all of his knowledge.")
            time.sleep(2)
            print("But your brain cannot handle the divine secrets.")
            time.sleep(1)
            print("Your brain flashes into steam.")
            print("You join Albert Einstein as his student in the afterlife.")
            time.sleep(1)
            print("Game over!")
            time.sleep(1)
            print("You have acquired ending 1.")
            repeat_story()
        else:
            print("You get the question WRONG!!!!!")
            time.sleep(1)
            print(f"{player_teacher} pulls out an orbital laser.")
            time.sleep(1)
            print("They point it at you.")
            time.sleep(1)
            deflect_qte = input("Quick! Type 'deflect' to deflect their attack: ")
            time.sleep(1)
            if deflect_qte == "deflect":
                print("Your adept typing skills form an impenetrable aura around you.")
                time.sleep(1)
                print(
                    f"The laser is deflected. It reflects off your aura shield and hits {player_teacher}."
                )
                time.sleep(1)
                print("Its might decimates the Earth. You are the only survivor.")
                time.sleep(1)
                print(
                    "Your aura protects you for trillions of years to come. Eventually, you froze in space and stopped thinking."
                )
                time.sleep(1)
                print("Game over! You have acquired ending 2.")
                time.sleep(1)
                repeat_story()

            else:
                print("You failed to deflect the attack.")
                time.sleep(1)
                print("The laser hits you in the face, incinerating your body.")
                time.sleep(1)
                print(
                    "You die. Your ashes are placed on display to warn those who come after."
                )
                time.sleep(1)
                print("Game over! You have acquired ending 3.")
                time.sleep(1)
                repeat_story()
    elif player_attendance.lower().strip(" ").strip("!") == "no":
        print("You choose to skip class.")
        skip_locations = [
            "the C-lounge",
            "the Williams lounge",
            "the Gilbert lounge",
            "a friend's classroom",
        ]
        print(f"You go to {random.choice(skip_locations)}.")
        print(
            "You have a good time skipping class, but the guilt gnaws at you deep down."
        )
        print("Suddenly, you hear the voice of Ms. Varghese around the corner!")
        if input("Do you hide? (yes/no): ").strip("!").lower() == "yes":
            print("You hide under a nearby table.")
            print("Her footsteps draw closer...")
            time.sleep(1)
            print("and closer...")
            time.sleep(1)
            print("and closer still...")
            time.sleep(1)
            print("Until a dark shadow obscures your vision.")
            print("She's right in front of the table.")
            player_breath = input(
                "She might notice you! Quick, type 'breath' to hold your breath: "
            )
            if player_breath == "breath":
                print("You hold your breath successfully. She doesn't notice you.")
                time.sleep(1)
                print("but...")
                time.sleep(1)
                print("She heard your TYPING!!")
                time.sleep(1)
                print("And she challenges you to a typing battle... to the death!")
                battle_word = random.choice(
                    ["onomatopoeia", "anadiplosis", "polyptoton", "trichiliocosm"]
                )
                if input(f"Type {battle_word}: ") == battle_word:
                    print("You win the typing battle!")
                    time.sleep(1)
                    print(
                        "In accordance with the rules of the typing battle, you take her place as the new principal of SLSS."
                    )
                    time.sleep(1)
                    print("You decide to give everyone free pizza.")
                    time.sleep(1)
                    print(
                        "This makes everyone in the school elated. The students are so happy that, in celebration, they hold a parade."
                    )
                    time.sleep(1)
                    print(
                        "They don't notice you in the crowd. You are crushed in the stampede."
                    )
                    time.sleep(1)
                    print("Game over!")
                    time.sleep(1)
                    print("You have acquired ending 4.")
                    time.sleep(1)
                    repeat_story()
                else:
                    print("You lose the typing battle.")
                    time.sleep(1)
                    print(
                        "In accordance with the rules of the typing battle, you will be executed."
                    )
                    time.sleep(1)
                    print(
                        "Your story serves as a cautionary tale to all class skippers. Attendance improves."
                    )
                    time.sleep(1)
                    print("Game over!")
                    time.sleep(1)
                    print("You have acquired ending 5.")
                    time.sleep(1)
                    repeat_story()
            else:
                print("You can't do it.")
                time.sleep(1)
                print("Your lungs are about to burst.")
                time.sleep(1)
                print(
                    "You take a gasping breath, and--like an airplane turbine--suck all the air out of the room."
                )
                time.sleep(1)
                print("Everyone in the room dies of oxygen deprivation.")
                time.sleep(1)
                print(
                    "You too, of course. Your blood boils from the low pressure, and you die."
                )
                time.sleep(1)
                print("Game over!")
                time.sleep(1)
                print("You have acquired ending 6.")
                repeat_story()
        else:
            print("You choose not to hide.")
            time.sleep(1)
            print("Her footsteps draw closer...")
            time.sleep(1)
            print("and closer...")
            time.sleep(1)
            print("and closer still...")
            time.sleep(1)
            print("Until you two come face-to-face.")
            time.sleep(1)
            print("'It's too late,' she says. 'You know what happens now.'")
            time.sleep(1)
            print("'Class skippers... are fed to the Great Elevator.'")
            time.sleep(1)
            print("This judgment is absolute.")
            time.sleep(1)
            print(
                "You are taken to the entrance of the elevator below the science wing."
            )
            time.sleep(2)
            print("You gaze into the abyss.")
            time.sleep(2)
            print("It gazes back into you.")
            time.sleep(2)
            print("Before you are thrown into it and swallowed whole.")
            time.sleep(1)
            print("Game over!")
            time.sleep(1)
            print("You have acquired ending 7.")
            repeat_story()
    else:
        print("That's not a yes/no response.")
        time.sleep(1)
        print(
            "The universe is unable to handle your decision. Reality fractures apart. You die."
        )
        time.sleep(1)
        print("Game over! You have acquired the secret ending.")
        time.sleep(1)
        repeat_story()


school_story()
