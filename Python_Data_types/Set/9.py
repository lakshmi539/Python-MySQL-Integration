"""9. Write a program to count the number of unique words in a sentence. """
s = "The roses are red The roses are beautiful"

words = s.split()
unique = set(words)

print("Number of unique words:", len(unique))
