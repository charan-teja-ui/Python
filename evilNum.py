n = int(input())
count = 0

while n > 0:
    if n % 2 == 1:
        count += 1
    n = n // 2

if count % 2 == 0:
    print("Evil Number")
else:
    print("Not an Evil Number")
