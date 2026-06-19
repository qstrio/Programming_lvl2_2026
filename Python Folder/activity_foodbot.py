# Food Bot
# Author: Sarah
# 17 February 2026
import random

# Bot asks the user what their favourite food is,
# analyzes their choice, and
# suggests a restaurant that is the same type of food

italian_foods = ["pasta", "tiramisu", "carbonara"]
japanese_foods = ["sushi", "udon", "nigiri", "tempura"]
western_foods = ["hamburger", "sandwich", "fries", "french fries"]
restaurant_responses = [
    "Hmm... a great choice is ",
    "I think a good restaurant is ",
    "You should try eating at ",
]
good_restaurants = [
    "Gingeri!",
    "the IKEA food court!",
    "Chef Tian's!",
    "Bubble Waffle!",
]

# Ask user what their fave food is
fave_food = input("What's your favourite food? Enter it here: ")
# If they say pizza:
#   Suggest a good pizza restaurant
if fave_food.lower().strip("!").strip(" ") == "pizza":
    print("Oooo, pizza!")
    print("You should definitely go to...")
    print("BEST PIZZA!!!!")
    print("It's in Wiliamsburg in Brooklyn, New York.")
# If they say "spaghetti"
#   Suggest a good italian restaurant
elif fave_food.lower().strip("!").strip(" ") in italian_foods:
    print("You should go to Cafe Latana!")
    print("It's on Commercial Drive in Vancouver.")
elif fave_food.lower().strip("!").strip(" ") in japanese_foods:
    print("Have you ever gone to Gami Sushi?")
    print("It's a very nice Japanese restaurant in Broadmoor.")
    print("It's fairly small and gets busy, but their food is great!")
elif fave_food.lower().strip("!").strip(" ") in western_foods:
    print("You should try going to WhiteSpot!")
    print("There's one at Science World in Vancouver.")
# If they say anything else:
#   Suggest a really good restaurant
else:
    print(random.choice(restaurant_responses) + random.choice(good_restaurants))
