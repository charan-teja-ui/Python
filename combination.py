
def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact *= i

    return fact


n = int(input("Enter n: "))
r = int(input("Enter r: "))

if n < 0 or r < 0 or r > n:
    print("Invalid input")
else:
    combination = factorial(n) // (
        factorial(r) * factorial(n - r)
    )

    print("Combination =", combination)
