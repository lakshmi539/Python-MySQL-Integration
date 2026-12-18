#Python program to count vowels in a string
s=input("Enter string:")
c=0
for i in s:
    if i in "aeiouAEIOU":
        c+=1
print("Vowel count:",c)