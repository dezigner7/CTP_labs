arr = [5, -2, -7, 4, -1, 8, -3, -9, -4, 2]

print("Пары отрицательных чисел, стоящих рядом:")
for i in range(len(arr) - 1):
    if arr[i] < 0 and arr[i + 1] < 0:
        print(arr[i], arr[i + 1])


arr = [4, 2, 7, 4, 9, 2, 1, 7, 5, 4]
new_arr = []

for x in arr:
    if x not in new_arr:
        new_arr.append(x)

print("Новый массив без дубликатов:", new_arr)

