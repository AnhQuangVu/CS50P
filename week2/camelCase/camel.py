def main():
    camel = input("camelCase: ")
    print(to_snake(camel))


def to_snake(text):
    result = ""
    for c in text:
        if c.isupper():
            result += "_" + c.lower()
        else:
            result += c
    return result


if __name__ == "__main__":
    main()