def main():
    while True:
        try:
            percent = convert(input("Fraction: "))
            break
        except (ValueError, ZeroDivisionError):
            pass
    print(gauge(percent))


def convert(fraction):
    # 1. tách thành x, y và đổi sang int   (sai → tự ra ValueError)
    # 2. nếu x > y hoặc x < 0 → raise ValueError
    # 3. return round(x / y * 100)           (y = 0 → tự ra ZeroDivisionError)

    x,y = fraction.split("/")
    x = int(x)
    y = int(y)
    if y == 0:
        raise ZeroDivisionError
    if x > y or x < 0:
        raise ValueError
    return round(x / y * 100)\
    
def gauge(percent):
    # 1. nếu percent <= 1 → return "E"
    # 2. nếu percent >= 99 → return "F"
    # 3. return f"{percent}%"

    if percent <= 1:
        return "E"
    elif percent >= 99:
        return "F"
    else:
        return f"{percent}%"


if __name__ == "__main__":
    main()