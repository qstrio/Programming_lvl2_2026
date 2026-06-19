# Zodiac Bot

user_year = int(input("What's your birth year? Enter it here: "))


# create a function that takes the remainder of the birth year
# this is quite useless but I wanted to make sure I remembered how functions worked
def year_remainder(birth_year):
    return birth_year % 12


if year_remainder(user_year) == 4:
    print("You're a rat! 🐀")
    print("The student who coded this is one, too.")
    print("Rats are intelligent and resourceful.")
elif year_remainder(user_year) == 5:
    print("You're an ox! 🐂")
    print("Oxen are stubborn but diligent.")
elif year_remainder(user_year) == 6:
    print("You're a tiger! 🐯")
    print("Tigers are brave and strong. You're a natural leader!")
elif year_remainder(user_year) == 7:
    print("You're a rabbit! 🐇")
    print("You have what is widely considered to be the luckiest sign.")
    print("Rabbits are gentle, sensitive, and associated with hope.")
else:
    print("Sorry, this area is still under development.")
