def lcm(a, b):
    if a > b:
        largest = a
    else:
        largest = b

    i = largest

    while True:
        if i % a == 0 and i % b == 0:
            return i
        i += 1
print(lcm(2, 3))