def employee_details(**data):
    for key,value in data.items():
        print(key,":",value)
employee_details(name="Anju",place="Aluva", mobile=9876543232)
employee_details(name="Arya",company="TCS", )
employee_details(name="Soorya",place="Kaloor")

def student(**data):
    for key,value in data.items():
        print(key,":",value)
student(name="Zara",age=22,id=121)
student(age=23,name="Anuj",place="Aluva")
