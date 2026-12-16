def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False
    if not s[0].isalpha() or not s[1].isalpha():
        return False
    if not s.isalnum():
        return False                
    seen_digit = False              # chưa gặp số nào
    for c in s:                     # đi qua từng ký tự
        if c.isdigit():             # ── c là SỐ
            if not seen_digit and c == "0":
                return False        #    số ĐẦU TIÊN mà là 0 → sai
            seen_digit = True       #    ghi nhớ: đã gặp số
        else:                       # ── c là CHỮ
            if seen_digit:
                return False        #    chữ sau số → sai
    return True                     # qua hết → hợp lệ
    return True


if __name__ == "__main__":
    main()