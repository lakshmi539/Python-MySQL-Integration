class Student:
    def __init__(self,age,name,mobile):
        self.name=name
        self.age=age
        self.mobile=mobile
    def display(self):
        print(self.name)
        print(self.age)
        print(self.mobile)
obj=Student("Anu",22,7879901234)
obj.display()
print(obj.name)
print(obj.age)
print(obj.mobile)