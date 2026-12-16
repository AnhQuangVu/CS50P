# def faces(input):
#     context = convert(input)
#     return context.replace(":)", "🙂").replace(":(", "🙁")


# input_text = input("Enter your text: ")
# output_text = faces(input_text)
# print(output_text)


    

def main():
    name = input("Enter your name: ")
    print(convert(name))

def convert(input):
    return input.replace(":)", "🙂").replace(":(", "🙁")

main()