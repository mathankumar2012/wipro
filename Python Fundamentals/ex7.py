for n in range(10, 100):
    f = True

    for i in range(2, n):
        if n % i == 0:
            f = False
            break

    if f:
        print(n)