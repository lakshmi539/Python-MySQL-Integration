class A:
    def methodA(self):
        print("Inside class A")
class B(A):
    def methodB(self):
        print("Inside class B")
class C(A):
    def methodC(self):
        print("Inside class C")
class D(A):
    def methodD(self):
        print("Inside class D")
b=B()
b.methodA()
b.methodB()
c=C()
c.methodA()
c.methodC()
d=D()
d.methodA()
d.methodD()