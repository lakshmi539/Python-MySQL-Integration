num = int(input("Enter a number:"))

if num < 0:
    print("Please enter a positive number")
elif num == 0:
    print("Number is Zero")
elif num == 1:
    print("1 is neither prime nor composite")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not a prime number")
            break
    else:
        print("It is a prime number")