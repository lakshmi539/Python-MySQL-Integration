from Data_types.user_defined_modules import operations
from operations import add,sub
import operations as o
n1=int(input())
n2=int(input())
print(add(n1,n2))
print(sub(n1,n2))
print(operations.mul(n1, n2))
print(o.div(n1,n2))