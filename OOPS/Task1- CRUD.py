
class StudentManagement:
    def __init__(self):
        self.Students=[]
    def add_student(self):
        st_id=int(input("Enter Student ID:"))
        st_name=input("Enter Student Name:")
        st_age=input("Enter Student age:")
        st_course=input("Enter Student course:")
        st_college=input("Enter Student college name:")
        student={
            "Student_ID":st_id,
            "Student_name":st_name,
            "Student_age":st_age,
            "Student_course":st_course,
            "Student_college":st_college
        }
        self.Students.append(student)
        print("New Student added successfully!")
    def view_student(self):
        print("______Student Details______")
        if not self.Students:
            print("No Students Added")
        else:
            for i in self.Students:
                print(i)
    def update_student(self):
        id=int(input("Enter student ID:"))
        for student in self.Students:
            if student["Student_ID"]==id:
                student["Student_name"]= input("Enter Student Name:")
                student["Student_age"]= int(input("Enter Student age:"))
                student["Student_course"]=input("Enter Student course:")
                student["Student_college"]=input("Enter Student college name:")
                print("Updated Successfully")
                return
        print("Student Not found")

    def delete_student(self):
        id = int(input("Enter student ID:"))
        for student in self.Students:
            if student["Student_ID"]==id:
                self.Students.remove(student)
                print("Student Deleted Successfully!")
                return
        print("Student not found")

ob=StudentManagement()
while True:
    print("****Welcome to Student Management System****")
    print("1.Add Student")
    print("2.View Student")
    print("3.Update Student")
    print("4.Delete Student")
    print("5.Exit")
    c=int(input("Enter your choice:"))
    if c==1:
        ob.add_student()
    elif c==2:
        ob.view_student()
    elif c==3:
        ob.update_student()
    elif c==4:
        ob.delete_student()
    elif c==5:
        break
    else:
        print("Invalid Choice!")

    
