"""2. Write a program to find the minimum number of character insertions required
to make a string a palindrome."""
s = input("Enter string: ")
count = 0
while True:
    if s == s[::-1]:
        break
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            s = s[:right + 1] + s[left] + s[right + 1:]
            count += 1
            break
        left += 1
        right -= 1
print("Minimum insertions:", count)
print("Palindrome:", s)
