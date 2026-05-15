import random

print("HOWDYA DOIN?")

def create_creature():
    colors = ["blue", "green", "purple", "orange", "silver"]
    animals = ["dragon", "duck", "turtle", "goat", "squirrel"]
    powers = ["teleportation", "laser vision", "super speed", "invisibility", "mind reading"]

    color = random.choice(colors)
    animal = random.choice(animals)
    power = random.choice(powers)

    return f"You created a {color} {animal} with the power of {power}."


def main():
    print("Random Creature Generator")
    print(create_creature())


if __name__ == "__main__":
    main()

print("This is a random creature generator for Git to VSCode integration.")
print ("Feel free to run this file to see what kind of creature you can create!")
print ("You can also edit the lists of colors, animals, and powers to create even more unique creatures!")
