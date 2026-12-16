menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00,
}


def main():
    total = 0                                # đặt NGOÀI vòng lặp
    while True:
        try:
            item = input("Item: ")      # chuẩn hoá: viết hoa chữ đầu mỗi từ
            item = item.title()            # viết hoa chữ đầu mỗi từ
            total += menu[item]              # tra giá món trong menu
            print(f"Total: ${total:.2f}")
        except KeyError:
            pass                             # món không có → bỏ qua, hỏi tiếp
        except EOFError:
            print()                          # xuống dòng cho đẹp
            break                            # Ctrl+Z → kết thúc


if __name__ == "__main__":
    main()