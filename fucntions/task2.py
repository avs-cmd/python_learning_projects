import math

def maa(n):
    sqr = math.sqrt(n)
    lo = math.log(n)
    si = math.sin(n)

    return sqr, lo, si

n = int(input("Enter a number: "))

sqr, lo, si = maa(n)

print("Square Root =", sqr)
print("Log =", lo)
print("Sin =", si)