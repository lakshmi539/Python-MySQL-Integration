l = [3, 4, -1, 1]
temp=0
for i in range(1,len(l)+2):
    if i not in l:
        print("First Missing positive:",i)
        break

