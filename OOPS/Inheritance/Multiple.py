class Father:
    def method1(self):
        print("Cooking")
class Mother:
    def method2(self):
        print("Cleaning")
class Child(Father,Mother):
    def method3(self):
        print("Drawing")
c=Child()
c.method1()
c.method2()
c.method3()