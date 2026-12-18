def hcf(x,y):
    if x<y:
        smallest=x
    else:
        smallest=y
    ghcf=0
    hcf=0
    for i in range(2,smallest+1):
        if x%i==0 and y%i==0:
            hcf=i
    return hcf
n1 = int(input())
n2 = int(input())
print("HCF = ",hcf(n1, n2))