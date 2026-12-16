
arr = [1, 2, 4, 5, 6]
n = 6

expected = n * (n + 1) // 2
actual = sum(arr)

print("Missing Number =", expected - actual)
