import random
print(random.randint(10,50))

my_list=[1,2,3,4,5,6,7,8,9,10]
random.shuffle(my_list)
print(my_list)

s=["Anju","Anu","Riya","Abhi","Aarav","Pranav","Maya"]
print(random.choice(s))
print(random.choices(s,k=6))
