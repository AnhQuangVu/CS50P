def checkCoin (coin):
    coin = int(coin)
    while True:
        if coin == 25 or coin == 10 or coin == 5:
            return True
        else:
            return False

def main():
    due = 50
    while due > 0:
        print(f"Amount Due: {due}")
        coin = int(input("Insert Coin: "))
        if checkCoin(coin):
            due = due - coin    
    print(f"Change Owed: {-due}")

if __name__ == "__main__":
    main()