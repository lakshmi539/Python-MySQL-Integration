l = [100, 4, 200, 1, 3, 2]

longest = 0

for i in l:
    if i + 1 in l:
        current = i
        count = 1

        while current + 1 in l:
            current += 1
            count += 1

        if count > longest:
            longest = count

print(longest)