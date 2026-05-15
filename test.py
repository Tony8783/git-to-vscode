def greet_user(name):
    return f"Hello, {name}. Your Python file is working."


def add_numbers(a, b):
    return a + b


def main():
    name = input("Enter your name: ")
    print(greet_user(name))

    number_one = float(input("Enter the first number: "))
    number_two = float(input("Enter the second number: "))

    total = add_numbers(number_one, number_two)
    print(f"The sum is {total}")


if __name__ == "__main__":
    main()

print("This is a test file for Git to VSCode integration.")
