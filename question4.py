def DisplayBinary():
    no = int(input("Enter a number: "))

    ans = bin(no)

    print("Binary equivalent:", ans[2:])

DisplayBinary()