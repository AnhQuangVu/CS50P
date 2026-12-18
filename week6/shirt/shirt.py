import os
import sys
from PIL import Image, ImageOps

VALID = [".jpg", ".jpeg", ".png"]      # các đuôi ảnh được chấp nhận


def main():
    # 1. Kiểm tra số tham số: phải đúng 2 (ảnh vào, ảnh ra)
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    # 2. Lấy đuôi file, đổi sang chữ thường
    in_ext = os.path.splitext(sys.argv[1])[1].lower()
    out_ext = os.path.splitext(sys.argv[2])[1].lower()

    # 3. Kiểm tra đuôi file
    if in_ext not in VALID:
        sys.exit("Invalid input")
    if out_ext not in VALID:
        sys.exit("Invalid output")
    if in_ext != out_ext:
        sys.exit("Input and output have different extensions")

    # 4. Mở ảnh input theo tên người dùng gõ
    try:
        photo = Image.open(sys.argv[1])
    except FileNotFoundError:
        sys.exit("Input does not exist")

    # 5. Ghép áo lên ảnh
    shirt = Image.open("shirt.png")             # ảnh áo (nền trong suốt)
    photo = ImageOps.fit(photo, shirt.size)     # resize + crop ảnh cho bằng cỡ áo
    photo.paste(shirt, shirt)                   # dán áo; shirt thứ 2 là mask
    photo.save(sys.argv[2])                     # lưu theo tên người dùng gõ


if __name__ == "__main__":
    main()