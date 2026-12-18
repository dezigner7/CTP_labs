#1
n = int(input("Введите количество строк n: "))
m = int(input("Введите количество столбцов m: "))

matrix = list()

print("Введите элементы матрицы по строкам (через пробел):")
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

for row in matrix:
    row.sort()

print("Отсортированная матрица:")
for row in matrix:
    print(row)

#2

n = int(input("Введите количество строк n: "))
m = int(input("Введите количество столбцов m: "))

matrix = list()

print("Введите элементы матрицы по строкам (через пробел):")
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

for i in range(n):
    min_val = min(matrix[i])
    min_idx = matrix[i].index(min_val)
    
    if min_val % 2 == 0:
        matrix[i][min_idx] = 0
    else:
        matrix[i][min_idx] = 1

print("Новая матрица:")
for row in matrix:
    print(row)
