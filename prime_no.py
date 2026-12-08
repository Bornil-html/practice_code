
def main():
    user = int(input("Enter your number: "))
    isprime = True

    if user <= 1:
        isprime = False
    else:
        for i in range (2, user // 2):
            if user % i == 0:
                isprime = False
                break

    if isprime == True:
            print(f"{user} is a prime number")
    else:
            print(f"{user} is not a prime number")

if __name__ == "__main__":
     main()
