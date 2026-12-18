n1 = input("Enter the string:")
n = n1.lower()

visited = []
count = []
for i in n:
    if i not in visited:
        visited.append(i)

        ch = []
        for j in n:
            if i == j:
                ch.append(j)

        count.append(len(ch))
largest = count[0]
second = 0

for i in range(1, len(count)):
    if count[i] > largest:
        second = largest
        largest = count[i]
    elif count[i] > second and count[i] != largest:
        second = count[i]

for i in range(len(visited)):
    ch = visited[i]
    c = 0
    for j in n:
        if ch == j:
            c += 1
    if c == second:
        print(ch)
        break