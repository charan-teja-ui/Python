
n = int(input("Enter a number: "))

while n > 9:
    sum = 0

    while n > 0:
        sum += n % 10
        n //= 10

    n = sum

if n == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")
