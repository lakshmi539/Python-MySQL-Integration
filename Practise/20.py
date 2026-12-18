def gcd(a, b):
    if a < b:
        smaller = a
    else:
        smaller = b

    greatest = 1

    for i in range(1, smaller + 1):
        if a % i == 0 and b % i == 0:
            greatest = i

    return greatest

print(gcd(12, 18))