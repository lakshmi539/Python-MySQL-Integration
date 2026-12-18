"""7.Write a program to find all prime numbers present in a list."""
l = [2, 4, 5, 7, 9, 11, 15]
for i in l:
    c = 0
    for j in range(1, i + 1):
        if i % j == 0:
            c += 1
    if c == 2:
        print(i)
