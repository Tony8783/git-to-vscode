import random
# testing wink
# yahoo
# ok i gotta


def make_silly_sentence():
    animals = ["penguin", "llama", "frog", "raccoon", "hamster"]
    actions = ["danced with", "argued with", "invented", "chased", "ignored"]
    objects = ["a toaster", "a cloud",
               "three socks", "a tiny robot", "a sandwich"]

    animal = random.choice(animals)
    action = random.choice(actions)
    object_item = random.choice(objects)

    return f"The {animal} {action} {object_item}."


def count_down_from(number):
    for value in range(number, 0, -1):
        print(value)

    print("Nonsense complete.")


def main():
    print("Welcome to the nonsense generator.")
    print(make_silly_sentence())

    count_down_from(5)


if __name__ == "__main__":
    main()

print("This is a nonsense file for Git to VSCode integration.")
