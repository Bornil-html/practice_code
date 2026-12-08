

def main():
    first = 0
    second = 1
    user = int(input("Enter the range: "))

    for i in range (user):
        print(first)
        next = first + second
        first = second
        second = next

if __name__ == "__main__":
    main()