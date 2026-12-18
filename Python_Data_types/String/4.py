"""4. Write a program to find all substrings of a given string without using built-in
libraries. """
s=input("Enter string:")
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        print(s[i:j])



