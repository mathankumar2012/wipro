n = int(input("Enter a number: "))

if n <= 1:
    print("Not Prime")
else:
    f = True
    for i in range(2, n):
        if n % i == 0:
            f = False
            break

    if f:
        print("Prime")
    else:
        print("Not Prime")