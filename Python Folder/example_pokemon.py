# pokemon classes
# author: sarah
# 4 May

# Creating classes to represent pokemon

import random


class Pokemon:
    def __init__(self):
        # constructor
        self.nickname = "Pokemon"
        self.type = "normal"
        self.evil = False
        self.shiny = False
        if random.random() < (1 / 4096):
            self.shiny = True
        print("A pokemon is born!")

    def tackle(self):
        print(f"{self.nickname} used tackle.")


class Pikachu(Pokemon):
    def __init__(self):
        # constructor for pikachu
        super().__init__()  # superclass constructor
        self.nickname = "Pikachu"
        self.type = "electric"

    def thundershock(self, pokemon: Pokemon):
        print(f"{self.nickname} used thundershock on {pokemon.nickname}!")


# make 2 pokemon

pokemon_one = Pokemon()
pokemon_two = Pokemon()
pokemon_three = Pikachu()

print(f"Pokemon_one's name is {pokemon_one.nickname}!")
print(f"Pokemon_two's name is {pokemon_two.nickname}!")
print(f"Pokemon_three's name is {pokemon_three.nickname}!")

pokemon_one.nickname = "Gerald"
print(f"Pokemon_one's name is {pokemon_one.nickname}!")

pokemon_one.tackle()
pokemon_two.tackle()
pokemon_three.tackle()
pokemon_three.thundershock(pokemon_one)
