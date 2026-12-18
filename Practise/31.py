y=int(input("Enter the year:"))
if y%4==0:
    if y%100!=0 :
        print("Leap year1")
    elif y%400==0:
        print(" Leap")
    else:
        print("Not Leap")
else:
    print("Not leap")