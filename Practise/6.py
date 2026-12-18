class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)

    def total_marks(self):
        total = 0
        for i in self.marks:
            total += i
        return total

    def average(self):
        avg = self.total_marks() / len(self.marks)
        return avg


s = Student("Lakshmi", 101, [80, 90, 85])

s.display()
print("Total Marks:", s.total_marks())
print("Average Marks:", s.average())