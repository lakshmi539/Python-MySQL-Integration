"""5. Write a program to remove all duplicate characters from a string while
preserving their first occurrence."""
n=input("Enter the string:")
visited=[]
for i in n:
    if i not in visited:
        visited.append(i)
res="".join(visited)
print(res)

