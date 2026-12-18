class employee:
    def __init__(self,name,id,salary):
        self.name=name
        self.id=id
        self.salary=salary
    def display(self):
        print("Name:",self.name)
        print("ID:",self.id)
        print("Salary:",self.salary)
    def increase(self):
        p=int(input("Enter the percentage:"))
        s=(p/100)*self.salary
        self.salary+=s
        print("Increased salary:",self.salary)
    def annual(self):
        a=self.salary*12
        print("Annual Salary is:",a)
    def status(self):
        if self.salary>=50000:
            print("High Salary")
        else:
            print("Normal Salary")
e=employee("Anu",12,40000)
e.display()
e.annual()
e.increase()
e.status()

