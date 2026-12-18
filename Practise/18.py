l = [1, 2, 3, 2, 3, 4, 5, 1]

current = 1
longest = 1

for i in range(len(l) - 1):
    if l[i] < l[i+1]:
        current += 1
    else:
        current = 1

    if current > longest:
        longest = current

print("Longest length:", longest)