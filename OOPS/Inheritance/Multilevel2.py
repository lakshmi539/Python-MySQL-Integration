class College:
    def __init__(self):
        self.college_name=""
        self.location=""
        self.contact=""
        self.university=""
    def college_data(self):
        self.college_name=input("Enter college name:")
        self.location=input("Enter college location:")
        self.contact=input("Enter contact number:")
        self.university=input("Enter university:")
    def college_details(self):
        print("____College Details____")
        print("College Name:",self.college_name)
        print("Location:",self.location)
        print("Contact Number:",self.contact)
        print("University:",self.university)
class Department(College):
    def __init__(self):
        self.dept_id=0
        self.dept_name=""
        self.HOD_Name=""
    def dept_data(self):
        self.dept_id=int(input("Enter department ID:"))
        self.dept_name=input("Enter department name:")
        self.HOD_Name=input("Enter HOD Name:")
    def dept_details(self):
        print("____Department Details____")
        print("Department ID:",self.dept_id)
        print("Departmnet name:",self.dept_name)
        print("HOD Name:",self.HOD_Name)
class Teacher(Department):
        def __init__(self):
            self.Teacher_id=0
            self.qualification=""
            self.experience=0
            self.email=""
        def teacher_data(self):
            self.Teacher_id=int(input("Enter Teacher ID:"))
            self.qualification=input("Enter qualification:")
            self.experience=int(input("Enter experience:"))
            self.email=input("Enter email:")
        def teacher_details(self):
            print("____Teacher Details____")
            print("Teacher id:",self.Teacher_id)
            print("Qualification:",self.qualification)
            print("Experience:",self.experience)
            print("Email:",self.email)
t=Teacher()
t.college_data()
t.college_details()
t.dept_data()
t.dept_details()
t.teacher_data()
t.teacher_details()
