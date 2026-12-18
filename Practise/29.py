
l1 = [12, 35, 1, 10, 34, 1]
l = 0
s = 0

for i in range(len(l1)):
    if l1[i] > l:
        s = l
        l = l1[i]
    elif l1[i] > s and l1[i] != l:
        s = l1[i]

print(l)
print(s)
