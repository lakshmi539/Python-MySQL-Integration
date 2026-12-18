st = 150
en = 160

for num in range(st, en+1):
    p = len(str(num))
    temp = num
    total = 0

    while temp > 0:
        dig = temp % 10
        total += dig ** p
        temp = temp // 10

    if total == num:
        print(num)