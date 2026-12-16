import sys


def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    if not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")

    try:
        print(count_lines(sys.argv[1]))
    except FileNotFoundError:
        sys.exit("File does not exist")


def count_lines(filename):
    count = 0
    with open(filename, encoding="utf-8") as file:
        for line in file:
            line = line.lstrip()               # bỏ khoảng trắng đầu dòng
            if not line:                       # dòng trống → bỏ qua
                continue
            if line.startswith("#"):          # dòng comment → bỏ qua
                continue
            count += 1
    return count


if __name__ == "__main__":
    main()