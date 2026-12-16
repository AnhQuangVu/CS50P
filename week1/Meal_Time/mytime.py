def convert(time):
    hour, minute = time.strip().strip().lower().split(":")
    hour = int(hour)
    minute = int(minute)
    return hour+minute/60
def main():
    time = input("Enter time : ")
    time = convert(time)
    if 7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")

if __name__ == "__main__":
    main()
