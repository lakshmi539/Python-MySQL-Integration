res=lambda x,y:x+y
print(res(2,3))
re=lambda x:x**2
print(re(2))
r=lambda x:"even" if x%2==0 else "odd"
print(r(2))
ro=lambda x,y:max(x,y)
print(ro(2,3))

a=lambda x,y:"x is larger" if x>y else "y is larger"
print(a(2,3))