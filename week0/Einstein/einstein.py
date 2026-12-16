def einstein(m):
    c= 300000000
    return m * c ** 2


def main():
    mass = int(input("Enter mass in kilograms: "))
    energy = einstein(mass)
    print(energy)

main()
