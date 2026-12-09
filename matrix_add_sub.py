

def main():
    rows = int(input("Enter the number of rows: "))
    columns = int(input("Enter the number of columns: "))

    print("Enter the elements of matrix A: ")
    A = []
    for i in range(rows):
        row = []
        for j in range(columns):
            row.append(int(input()))
        A.append(row)
    print("Enter the elements of matrix B: ")
    B = []
    for i in range(rows):
        row = []
        for j in range(columns):
            row.append(int(input()))
        B.append(row)

    add = []
    sub = []
    for i in range(rows):
        add_rows = []
        sub_rows = []
        for j in range(columns):
            add_rows.append(A[i][j] + B[i][j])
            sub_rows.append(A[i][j] - B[i][j])
        add.append(add_rows)
        sub.append(sub_rows)

    print("A + B = ")
    for i in range(rows):
        for j in range(columns):
            print(add[i][j], end = " ")
        print()
    print("A - B = ")
    for i in range(rows):
        for j in range(columns):
            print(sub[i][j], end = " ")
        print()


if __name__ == "__main__":
    main()
