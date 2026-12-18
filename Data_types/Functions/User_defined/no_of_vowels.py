def count_vowels(string):
    count = 0
    for i in string:
        if i in "aeiouAEIOU":
            count += 1
    return count
s = input("Enter your string: ")
print(count_vowels(s))