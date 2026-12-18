"""1. Write a program to remove duplicate elements from a list while preserving
the original order."""
l=[5,5,1,3,3,2,1]
visited=[]
for i in (l):
    if i not in visited:
        visited.append(i)
print(visited)

