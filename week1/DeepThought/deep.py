def deep(input):
    input = input.lower().strip()
    if input == "forty-two" or input == "forty two" or input == "42":
        return "Yes"
    else:
        return "No"

def main():
    input_text = input("Enter your text: ")
    output_text = deep(input_text)
    print(output_text)

main()