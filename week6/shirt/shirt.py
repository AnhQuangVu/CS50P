import os
import sys
from PIL import Image, ImageOps

VALID = [".jpg", ".jpeg", ".png"]


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    in_ext = os.path.splitext(sys.argv[1])[1].lower()     # "before1.JPG" → ".jpg"
    out_ext = os.path.splitext(sys.argv[2])[1].lower()     # "after.png" → ".png"

    if in_ext not in VALID:
        sys.exit("Invalid input")
    if out_ext not in VALID:                               # out_ext không hợp lệ
        sys.exit("Invalid output")
    if in_ext != out_ext:                                  # hai đuôi khác nhau
        sys.exit("Input and output have different extensions")

    try:
        photo = Image.open(sys.argv[1])
    except FileNotFoundError:
        sys.exit("Input does not exist")

    shirt = Image.open("shirt.png")
    # ... fit, paste, save (theo ví dụ ở trên)

shirt = Image.open("shirt.png")                 # mở ảnh áo
photo = Image.open("before1.jpg")               # mở ảnh input
photo = ImageOps.fit(photo, shirt.size)         # resize + crop ảnh input cho bằng kích thước áo
photo.paste(shirt, shirt)                       # dán áo lên; tham số thứ 2 là "mask" → giữ phần trong suốt
photo.save("after1.jpg")   

if __name__ == "__main__":
    main()