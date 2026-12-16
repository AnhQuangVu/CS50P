def to_twttr(text):
    """Convert text to Twitter style by removing vowels."""
    vowels = "aeiouAEIOU"
    return ''.join(char for char in text if char not in vowels)

def main():
    input_text = input("Enter your text: ")
    output_text = to_twttr(input_text)
    print(output_text)

if __name__ == "__main__":
    main()