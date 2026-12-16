def value(greeting):
    input = greeting.lower().strip()
    pay = 0
    if input.startswith("hello"):
        pay = 0
    elif input.startswith("h"):
        pay = 20
    else:
        pay = 100
    return pay

def main():
    input_text = input("Enter your text: ")
    print(f"${value(input_text)}")

if __name__ == "__main__":
    main()