n = int(input("Size of square matrix: "))

matrix = []

for _ in range(n):
    matrix.append(list(map(int, input().split())))

target = int(input("Target: "))

l = 0
r = n * n - 1

while l <= r:
    mid = (l + r) // 2

    i = mid // n
    j = mid % n

    if matrix[i][j] == target:
        print("Found at:", i, j)
        break
    elif matrix[i][j] > target:
        r = mid - 1
    else:
        l = mid + 1
else:
    print("Not Found")
