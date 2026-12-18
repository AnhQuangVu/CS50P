import re


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    match = re.fullmatch(r"(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})", ip)
    if not match:
        return False                     # sai định dạng #.#.#.#
    for number in match.groups():        # groups() = 4 số trong 4 cặp ngoặc
        if int(number) < 0 or int(number) > 255:  # số nằm ngoài 0–255?
            return False
    return True


if __name__ == "__main__":
    main()