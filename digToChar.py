def replaceDigits(s):
    arr = list(s)

    for i in range(1, len(arr), 2):
        x = int(arr[i])
        arr[i] = chr(ord(arr[i - 1]) + x)

    return ''.join(arr)


s = input()

print(replaceDigits(s))
