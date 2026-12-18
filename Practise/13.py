l = [16, 17, 4, 3, 5, 2]

leaders = []

for i in range(len(l)):
    leader = True
    for j in range(i + 1, len(l)):
        if l[i] <= l[j]:
            leader = False
            break
    if leader:
        leaders.append(l[i])
print("Leaders:", leaders)