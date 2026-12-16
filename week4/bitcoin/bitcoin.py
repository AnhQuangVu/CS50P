import os
import sys
import requests


def main():
    # 1. Kiểm tra tham số dòng lệnh
    if len(sys.argv) < 2:
        sys.exit("Missing command-line argument")
    try:
        n = float(sys.argv[1])                     # đổi sys.argv[1] sang float
    except ValueError:
        sys.exit("Command-line argument is not a number")

    # 2. Gọi API
    key = os.environ.get("COINCAP_API_KEY")      # đọc key từ biến môi trường
    try:
        response = requests.get(
            f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={key}"
        )
        response.raise_for_status()              # lỗi HTTP (sai key, 404...) → báo lỗi
        data = response.json()                   # chuyển JSON thành dict
    except requests.RequestException as e:
        sys.exit(f"Could not fetch price: {e}")


    price = float(data["data"]["priceUsd"])
    print(f"${n * price:,.4f}")



if __name__ == "__main__":
    main()