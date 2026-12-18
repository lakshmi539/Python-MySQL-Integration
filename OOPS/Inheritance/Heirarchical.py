class Employee:
    def work(self):
        print("Employee is working....")
class Developer(Employee):
    def code(self):
        print("Developer writes the code....")
class Tester(Employee):
    def test(self):
        print("Tester tests the code.....")
d=Developer()
d.work()
d.code()
t=Tester()
t.work()
t.test()