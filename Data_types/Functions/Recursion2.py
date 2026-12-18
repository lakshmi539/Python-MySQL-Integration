def myfunction(num):
    if num==1:
        return
    print(num)
    myfunction(num-1)
myfunction(10)