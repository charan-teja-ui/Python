
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


n = int(input("Enter a number: "))

temp = n
digits = len(str(n))
divisor = 10 ** (digits - 1)

circular = True

for i in range(digits):
    if not is_prime(temp):
        circular = False
        break

    temp = (temp % 10) * divisor + temp // 10

if circular:
    print(n, "is a Circular Prime")
else:
    print(n, "is not a Circular Prime")
