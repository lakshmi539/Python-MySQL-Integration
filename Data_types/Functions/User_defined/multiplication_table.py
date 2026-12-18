def mul_table(n):
    for i in range(1,11):
        print(n ,"*" ,i ,"=" ,n*i)
n1 = int(input("Enter the number:"))
print(f"Multiplication table of {n1}:")
mul_table(n1)