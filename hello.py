name = input("What is your name? ").strip().title()


# print("Hello, " + name + "!")
    # print("Welcome to the program.", name + "!", sep="% ", end=" Have a great day!")

first, last = name.split(" ")


print(f"Hello, {last}!")