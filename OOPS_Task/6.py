
class Employee:
    emp = []

    def add_employee(self):
        employee_id = int(input("Enter ID: "))
        employee_name = input("Enter employee name: ")
        basic_salary = float(input("Enter salary: "))

        employee = {
            "id": employee_id,
            "name": employee_name,
            "bs": basic_salary,
            "hra": 0,
            "da": 0,
            "pf": 0,
            "gs": 0,
            "ns": 0
        }

        self.emp.append(employee)
        self.calculate_salary(employee)
        print("Employee added successfully!")

    def calculate_salary(self, i):
        b = i["bs"]

        i["hra"] = b * 0.20
        i["da"] = b * 0.10
        i["pf"] = b * 0.12
        i["gs"] = b + i["hra"] + i["da"]
        i["ns"] = i["gs"] - i["pf"]

    def display_employee(self):
        if not self.emp:
            print("Empty")
            return

        for e in self.emp:
            print("\n----- Employee Salary Details -----")
            print("Employee ID:", e["id"])
            print("Employee Name:", e["name"])
            print("Basic Salary:", e["bs"])
            print("HRA:", e["hra"])
            print("DA:", e["da"])
            print("PF:", e["pf"])
            print("Gross Salary:", e["gs"])
            print("Net Salary:", e["ns"])

    def update_salary(self):
        id = int(input("Enter ID: "))

        for e in self.emp:
            if e["id"] == id:
                new = float(input("Enter new basic salary: "))
                e["bs"] = new

                self.calculate_salary(e)

                print("Salary updated successfully!")
                return

        print("Employee not found!")

    def search_employee(self):
        id = int(input("Enter ID: "))

        for i in self.emp:
            if i["id"] == id:
                print("\n----- Employee Details -----")
                print(i)
                return

        print("Employee not found!")

    def exit(self):
        print("Exiting Employee Salary Management System!")


e = Employee()

while True:
    print("\n_____ Employee Management System _____")
    print("1. Add Employee")
    print("2. Display Employee")
    print("3. Update Salary")
    print("4. Search Employee")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        e.add_employee()
    elif ch == 2:
        e.display_employee()
    elif ch == 3:
        e.update_salary()
    elif ch == 4:
        e.search_employee()
    elif ch == 5:
        e.exit()
        break
    else:
        print("Invalid choice!")
