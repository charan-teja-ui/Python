
arr = [2, 2, 1, 1, 2, 2, 2]

n = len(arr)

candidate = 0
count = 0

for i in range(n):
    if count == 0:
        candidate = arr[i]

    if arr[i] == candidate:
        count += 1
    else:
        count -= 1

count = 0

for i in range(n):
    if arr[i] == candidate:
        count += 1

if count > n // 2:
    print("Majority Element:", candidate)
else:
    print("No Majority Element")
