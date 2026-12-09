


def gcd(a, b):
    while b != 0:
        temp = b
        b = a % b
        a = temp
    return a

def main():
    num1 = int(input("Enter your first num: "))
    num2 = int(input("Enter your second num: "))

    g = gcd(num1, num2)
    l = int((num1 / g)* num2)

    print(f"The gcd of {num1} and {num2} is {g}")
    print(f"The lcm of {num1} and {num2} is {l}")


if __name__ == "__main__":
    main()