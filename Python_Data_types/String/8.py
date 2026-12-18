"""8 Write a program to check whether two strings are equal without using the ==
operator."""
s1 = input("Enter string: ")
s2 = input("Enter string: ")
equal=True
if len(s1)!=len(s2):
    equal=False
else:
    for i in range(len(s1)):
        if s1[i]!=s2[i]:
            equal=False
            break
if equal:
    print("Equal Strings")
else:
    print("Not equal")
