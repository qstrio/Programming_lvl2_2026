# Working with Files
# Author: Sarah
# 2 March 2026

# Use Python to read info from an external file

# Open the file
file = open("Data/sfu_best_cmpt120.csv")

# Create buckets for each cafe
starbucks_votes = 0
renaissance_votes = 0
timhortons_votes = 0
bubbleworld_votes = 0
mack_votes = 0

# Find the fave burrito place
guadalupe_votes = 0
quesada_votes = 0

for line in file:
    # Take the line and split the line wherever there is a comma
    line_as_list = line.split(",")
    # Get the item at index 2
    fave_cafe = line_as_list[2]
    fave_burrito = line_as_list[5]
    if fave_cafe == "Starbucks":
        starbucks_votes += 1
    elif fave_cafe == "Renaissance":
        renaissance_votes += 1
    elif fave_cafe == "Tim Horton's":
        timhortons_votes += 1
    elif fave_cafe == "Bubble World":
        bubbleworld_votes += 1
    elif fave_cafe == "Mackenzie Cafe":
        mack_votes += 1
    # fave burrito algorithm
    if fave_burrito == "Guadalupe (MBC)":
        guadalupe_votes += 1
    elif fave_burrito == "Quesada (Cornerstone)":
        quesada_votes += 1

# print the results
print("Results: ------------")
print("--FAVOURITE CAFE--")
print(f"Starbucks: {starbucks_votes}")
print(f"Renaissance: {renaissance_votes}")
print(f"Tim Horton's: {timhortons_votes}")
print(f"Bubble World: {bubbleworld_votes}")
print(f"Mackenzie Cafe: {mack_votes}")
print(f"""--FAVOURITE BURRITO--
Guadalupe: {guadalupe_votes}
Quesada: {quesada_votes}
-----------------------""")


# Close the file
file.close()
