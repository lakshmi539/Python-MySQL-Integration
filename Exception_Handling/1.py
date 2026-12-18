#ValueError handling
try:
    n=int(input("Enter a number:"))
    print("Entered value is:",n)
except ValueError:
    print("Please enter a numeric value!")