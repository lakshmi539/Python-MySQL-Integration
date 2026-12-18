"""3. Write a program to find the frequency of each character in a string."""
s=input("Enter string:")
n=s.lower()
visited=[]
for i in n:
    if i not in visited:
        count=0
        for j in n:
            if i==j:
                count+=1
        print(i,count)
        visited.append(i)




