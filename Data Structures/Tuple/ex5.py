l = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

n = []

for i in l:
    t = i[:-1] + (100,)
    n.append(t)

print(n)