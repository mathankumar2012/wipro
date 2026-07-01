s = {10, 20, 30, 40, 50}

print("Original Set:", s)

i = int(input("Enter item to remove: "))

if i in s:
    s.remove(i)
    print("Updated Set:", s)
else:
    print("Item not found")