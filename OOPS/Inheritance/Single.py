class A:
    def method1(self):
        print("Inside class A")
class B(A):
    def method2(self):
        print("Inside class B")
ob1=A()
ob2=B()
ob1.method1()
ob2.method1()
ob2.method2()