def greeting(name):
    return f"Hello, {name}, nice to meet you!"

def main():
    # Input
    name = input("What is your name? ")

    # Calling the function greeting with the name variable and storing the result in a new variable called greeting
    greeting_message = greeting(name)
    
    # Output
    print(greeting_message)


    # the challenge version without variables (this one is interesting)
    print(f"Hello, {input('What is your name? ')}, nice to meet you!")

if __name__ == "__main__":
    main()
