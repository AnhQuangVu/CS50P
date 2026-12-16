def Math_Interpreter():
    input_text = input("Enter your math expression: ")
    try:
        x,y,z = input_text.split()
        x = float(x)
        z = float(z)
        if y == "+":
            print(x + z)
        elif y == "-":
            print(x - z)
        elif y == "*":
            print(x * z)
        elif y == "/":
            if z == 0:
                print("Error: Division by zero")
            else:
                print(f"{x / z:.1f}")
        else:
            print("Error: Invalid operator")
    except ValueError:
        print("Error: Invalid input format. Please enter in the format 'number operator number'.")

def main():
    Math_Interpreter()

main()
