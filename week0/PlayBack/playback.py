def playback(input):
    return input.replace(" ", "...")
    # for i in range(len(input)):
    #     if input[i] == " ":
    #         input = input[:i] + "..." + input[i+1:]
    # return input

input_text = input("Enter your text: ")
output_text = playback(input_text)
print(output_text)




