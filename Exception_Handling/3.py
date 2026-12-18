#KeyError Handling
try:
    d={"Name":"Anu","Age":22,"Place":"Aluva"}
    print(d)
    n=input("Enter the key to access:")
    print("Value is:",d[n])
except KeyError:
    print("Invalid Key!")