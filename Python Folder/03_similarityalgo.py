# Similarity Algorithm
# Author: Sarah Wang
# March 9, 2026

# Develop an algorithm to calculate how similar one profile is to others

# apo er: admonition + shelter start, inclusiveness optional
# aponia2 start: 1 3 4 6
# griseo2
# sakura2
# kalpas2
# mobi1??????? idk this build isnt really doing dmg??? maybe ill take mobi1 next time

my_profile = [
    "Tim Horton's",
    "Noodle Waffle Cafe",
    "Pizza Hut",
    "Guadalupe (MBC)",
    "Steve's Poke Bar",
]

# Create buckets for highest score
highest_score_names = []
highest_score = -1  # highest score could be zero

# Open the file
with open("Data/sfu_best_cmpt120.csv") as file:
    for result in file:
        results = result.strip().split(",")

        current_score = 0

        for item in my_profile:
            if item in results:
                current_score += 1
        # test here.
        current_name = results[1]
        if current_score > highest_score:
            # woah cool list formatting
            highest_score_names = [current_name]
            highest_score = current_score
        elif current_score == highest_score:
            highest_score_names.append(current_name)

print(f"The highest score is {highest_score}!")
print("The people that are most similar are:")
for name in highest_score_names:
    print(name)


# Save the person's name
# Save the person's score
# If the current similarity score == to the highet
# Add this person's name
