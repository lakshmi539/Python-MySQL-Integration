

class Employee:
    emp=[]

    def add_employee(self):
        employee_id = int(input("Enter ID:"))
        employee_name = input("Enter employee name:")
        department = input("Enter department:")
        salary = float(input("Enter salary:"))
        employee={
            "id":employee_id,
            "name":employee_name,
            "dep":department,
            "salary":salary
        }
        self.emp.append(employee)
        print("Employee added successfully!")
    def display_employee(self):
        if not self.emp:
            print("Empty")
            return
        for e in self.emp:
            print("Employee ID:",e["id"])
            print("Employee Name:",e["name"])
            print("Department:",e["dep"])
            print("Salary:",e["salary"])
    def update_salary(self):
        id=int(input("Enter ID:"))
        for e in self.emp:
            if e["id"]==id:
                new=float(input("Enter new salary:"))
                e["salary"]=new
                print("Salary updated!")
                return
        print("Not found!")

    def search_employee(self):
        id = int(input("Enter ID:"))
        for i in self.emp:
            if i["id"]==id:
                print("Employee ID:", i["id"])
                print("Employee Name:", i["name"])
                print("Department:", i["dep"])
                print("Salary:", i["salary"])
                return
        print("Not found")
e =Employee()
while True:
    print("_________Employee Management System__________")
    print("1.Add employee")
    print("2.Display employee")
    print("3.Update Salary")
    print("4.Search employee")
    print("5.Exit")
    ch=int(input("Enter choice:"))
    if ch ==1:
        e.add_employee()
    elif ch==2:
        e.display_employee()
    elif ch==3:
        e.update_salary()
    elif ch==4:
        e.search_employee()
    elif ch==5:
        break
    else:
        print("Invalid choice!")




