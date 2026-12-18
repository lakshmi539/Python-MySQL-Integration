#without lambda
def square(x):
    return  x**2
r=square(5)
print(r)
#with lambda
result=lambda x:x**2
print(result(5))