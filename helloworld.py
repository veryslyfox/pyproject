i = 1
j = 1
for number in range(10000):
    (i, j) = (j, i + j)
    print(i)