import datetime
x=datetime.datetime.now()
print(x)
print("Abbreviated Day            :",x.strftime("%a"))
print("Full version of  the day   :",x.strftime("%A"))
print("Abbreviated Month          :",x.strftime("%b"))
print("Full version of the month  :",x.strftime("%B"))


print(x.strftime("%B %d ,%Y"))
print(x.strftime("%Y %B %d, %A"))
print("Today is",x.strftime("%A") ,"and Time is",x.strftime("%I.%M %p"))
print("Today is",x.strftime("%A, %B %#d, %Y"))
print(x.strftime("%#d/%m/%Y"))
print(x.strftime("%#d-%m-%Y"))
print(x.strftime("%A %#d,%Y"))
print(x.strftime("%Y %A %#d"))
print(x.strftime("%Y %A %#d"),",",x.strftime("%#I.%#M %p"))
print(x.strftime("%A,%#d-%B-%Y"))
print(x.strftime("%#d %B %Y | %I.%M%p"))
print(x.strftime("%Y/%m/%#d  %H.%M"))
print("Today is", x.strftime("%A"), "the", x.strftime("%#d"), "th of", x.strftime("%A %Y"))



