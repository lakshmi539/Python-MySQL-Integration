class Animal:
    def sound(self):
        print("Animals make sounds....")
    def type(self):
        print("Animals are of different type....")
class Dog(Animal):
    def sound(self):
        print("Dog barks....")
d=Dog()
a=Animal()
a.sound()
d.sound()
d.type()