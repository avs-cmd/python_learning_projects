def fact(n):
    if n == 0 or n == 1:
        return 1
    return n * fact(n - 1)

ask = int(input("Enter a number: "))
print("Factorial =", fact(ask))
    