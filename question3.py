def ChkPerfect():
    no = int(input("Enter a number: "))
    sum = 0

    for i in range(1, no):
        if no % i == 0:
            sum = sum + i

    if sum == no:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

ChkPerfect()