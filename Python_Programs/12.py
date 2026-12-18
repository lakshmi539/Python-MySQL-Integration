"""Write a program to compress a string by replacing consecutive repeated
characters with their occurrence count. """

n=input("Enter the string:")
res=""
count=1
for i in range(len(n)-1):
    if n[i]==n[i+1]:
        count+=1
    else:
        res=res+n[i]+str(count)
        count=1
res=res+n[len(n)-1]+str(count)
print(res)

