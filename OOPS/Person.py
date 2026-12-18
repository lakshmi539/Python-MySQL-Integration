class Person:
    def __init__(self,id,name,age,place,designation,company,salary,contact_no,email):
        self.id=id
        self.name=name
        self.age=age
        self.place=place
        self.designation=designation
        self.company=company
        self.salary=salary
        self.contact_no=contact_no
        self.email=email
    def person_details(self):
        print("ID:",self.id)
        print("Name:",self.name)
        print("Age:",self.age)
        print("Place:",self.place)
        print("Designation:",self.designation)
        print("Company:",self.company)
        print("Salary:",self.salary)
        print("Contact Number:",self.contact_no)
        print("Email:",self.email)
p1=Person(121,"Anuj",33,"Kaloor","Associate","TCS",40000,9284733378,"abc@gmail.com")
p1.person_details()
p2=Person(131,"Anu",30,"Kaloor","Trainee","TCS",30000,9284733378,"anu@gmail.com")
p2.person_details()