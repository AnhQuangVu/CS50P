months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
def main():
    while True:
        try:
            date = input("Date: ").strip()
            month, day, year = parse(date)
            break
        except ValueError:
            pass
    print(f"{year}-{month:02}-{day:02}")


def parse(date):
    # ── DẠNG SỐ: "9/8/1636" ──
    if "/" in date:
        month, day, year = date.split("/")            # tách theo "/"
        month = int(month)
        day = int(day)                       # đổi sang int
        year = int(year)                        # đổi sang int

    # ── DẠNG CHỮ: "September 8, 1636" ──
    else:
        month_name, day, year = date.split(" ")       # tách theo dấu cách " "
        if not day.endswith(","):
            raise ValueError              # thiếu dấu phẩy → sai
        day = int(day[:-1])               # bỏ dấu phẩy cuối rồi đổi sang int
        month = months.index(month_name) + 1
        year = int(year)                    # vị trí tháng trong list months, nhớ
    if not (1 <= month <= 12) or not (1 <= day <= 31):
            raise ValueError

    return month, day, year




if __name__ == "__main__":
    main()