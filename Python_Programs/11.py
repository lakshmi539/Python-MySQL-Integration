"""Write a program to find the length of the longest substring without repeating
characters. """
n=input("Enter the sentence:")
long=0
visited=[]
for i in n:
    if i not in visited:
        visited.append(i)
    else:
        break
if len(visited)>long:
    long=len(visited)
print(long)