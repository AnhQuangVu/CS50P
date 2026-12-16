def to_twttr(text):
    """Convert text to Twitter style by removing vowels."""
    vowels = "aeiouAEIOU"
    for char in text:
        if char in vowels:
            text = text.replace(char, "")
    return text

def main():
    input_text = input("Enter your text: ")
    output_text = to_twttr(input_text)
    print(output_text)

if __name__ == "__main__":
    main()