

def main():
    user = str(input("Enter your string: "))
    result = ""

    for ch in user:
        if 'a' <= ch <= 'z':
            result += chr(ord(ch) - 32)
        elif 'A' <= ch <= 'Z':
            result += chr(ord(ch) + 32)
        else:
            result += ch

    print(result)

if __name__ == "__main__":
    main()