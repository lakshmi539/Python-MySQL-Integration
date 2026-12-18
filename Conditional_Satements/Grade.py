name=input("Enter Student name:")
print("Enter marks for each subject below!")
p=int(input("Physics:"))
c=int(input("Chemistry:"))
m=int(input("Mathematics:"))
b=int(input("Biology:"))
z=int(input("Zoology:"))
t=p+c+m+b+z
per=(t/500)*100
print("__________Student Details__________")
if per>90:
    print("Grade: A")
elif per>= 80:
    print("Grade: B")
elif per>= 70:
    print("Grade: C")
elif per>= 60:
    print("Grade: D")
elif per>= 50:
    print("Grade: F")
elif per>= 40:
    print("Grade: Passed")
else:
    print("Failed")