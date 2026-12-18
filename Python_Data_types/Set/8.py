"""8. Write a program to find the maximum and minimum elements in a set."""
s={1,2,3,4}
maximum = next(iter(s))
minimum = next(iter(s))
for i in s:
    if i>maximum:
        maximum=i
    if i<minimum:
        minimum=i
print("Maximum:",maximum)
print("Minimum:",minimum)


