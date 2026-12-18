l = [7, 1, 5, 93, 6, 4]
maximum=0
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[j]>l[i]:
            d=l[j] - l[i]
            if d>maximum:
                maximum=d

print(maximum)