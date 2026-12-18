employee={"Name":"Abc","Age":43,"Place":"Abcd"}
print(employee)
print(employee["Name"])
print(employee["Age"])
print(employee["Place"])
employee["Company"]="TCS"
print(employee)
employee["Place"]="Kalamassery"
print(employee)
del employee["Age"]
print(employee)
employee.pop("Place")
print(employee)