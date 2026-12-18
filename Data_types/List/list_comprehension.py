names=["Veda","Devika","Aysha","anu","Medha","Arjun"]
new=[]
for name in names:
    if "A" in name or "a" in name:
        new.append(name)
print(new)

res=[name for name in names if "A" in name or "a" in name]
print(res)
