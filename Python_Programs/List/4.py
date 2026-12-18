"""4.Write a program to find the frequency of each element in a list."""
l=[1,2,2,3,4,4,5,5,6,7,8,9]
v=[]
for i in l:
    if i not in v:
        c=0
        for j in l:
            if i==j:
                c+=1
        print(i,"-",c)
        v.append(i)