class A:
    def method1(self):
        print("This is A")
class B(A):
    def method2(self):
        print("This is B")
class C(B):
    def method3(self):
        print("This is C")
ob=C()
ob.method1()
ob.method2()
ob.method3()