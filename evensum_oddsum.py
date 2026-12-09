

def main():
    evensum = 0 
    oddsum = 0
    n = int(input("Enter the range of numbers: "))
    for i in range(n):
        user = int(input("Enter the numbers: "))
        if user % 2 == 0:
            evensum += user
        else:
            oddsum += user
    print(f"The sum of even numbers is {evensum}")
    print(f"The sum of odd numbers is {oddsum}")


if __name__ == "__main__":
    main()
