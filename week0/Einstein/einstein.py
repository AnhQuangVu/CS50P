def einstein(m):
    c= 300000000
    return m * c ** 2


def main():
    mass = float(input("Enter mass in kilograms: "))
    energy = einstein(mass)
    print(f"The energy equivalent is {energy} joules.")

main()
