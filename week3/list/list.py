def count_list(lst):
    dict_count = {}
    for item in lst:
        if item in dict_count:
            dict_count[item] += 1
        else:
            dict_count[item] = 1
    return dict_count

def main():
    lst = []
    while True:
        try:
            item = input("Item: ").upper()
            lst.append(item)
        except EOFError:
            print()                          # xuống dòng cho đẹp
            dict_count = count_list(lst)
            for item in sorted(dict_count):
                print(f"{dict_count[item]} {item}")
            return None
            print(f"{item}: {dict_count[item]}")


if __name__ == "__main__":
    main()