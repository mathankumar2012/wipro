n = int(input("Enter a number: "))

o = n
r = 0

while n > 0:
    d = n % 10
    r = r * 10 + d
    n = n // 10

if o == r:
    print(o, "is a palindrome.")
else:
    print(o, "is not a palindrome.")