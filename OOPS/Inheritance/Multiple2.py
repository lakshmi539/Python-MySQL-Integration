class Company:
    def __init__(self):
        self.C_Name=""
        self.Location=""
    def company_data(self):
        self.C_Name=input("Enter company name:")
        self.Location=input("Enter location:")
    def display_company(self):
        print("____Company Details____")
        print("Company Name:",self.C_Name)
        print("Location:",self.Location)
class Department:
    def __init__(self):
        self.Dept_Id=0
        self.Dept_Name=""
    def dept_data(self):
        self.Dept_Id=int(input("Enter department ID:"))
        self.Dept_Name=input("Enter department name:")
    def display_dept(self):
        print("____Department Details____")
        print("Department ID:",self.Dept_Id)
        print("Department Name:",self.Dept_Name)
class Employee(Company,Department):
    def __init__(self):
        self.Emp_Name=""
        self.Emp_Id=0
        self.Salary=0
    def emp_data(self):
        self.Emp_Name=input("Enter name:")
        self.Emp_Id=int(input("Enter employee ID:"))
        self.Salary=float(input("Enter Salary:"))
    def display_emp(self):
        print("____Employee Details____")
        print("Employee Name:",self.Emp_Name)
        print("Employee ID:",self.Emp_Id)
        print("Salary:",self.Salary)

e=Employee()
e.company_data()
e.display_company()
e.dept_data()
e.display_dept()
e.emp_data()
e.display_emp()