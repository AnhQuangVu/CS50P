def file_input():
    name = input("Enter your name: ").lower().strip()
    if name.endswith(".jpg") or name.endswith(".jpeg"):
        return "image/jpeg"
    elif name.endswith(".jpeg"):
        return "image/jpeg"
    elif name.endswith(".png"):
        return "image/png"

    elif name.endswith(".gif"):
        return "image/gif"
    elif name.endswith(".pdf"):
        return "application/pdf"
    elif name.endswith(".txt"):
        return "text/plain"
    elif name.endswith(".zip"):
        return "application/zip"
    else:
        return "application/octet-stream"   

def main():
    output_text = file_input()
    print(output_text)

main()


       