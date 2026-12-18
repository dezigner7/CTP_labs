#1
matrix = list()

with open("ФИО_группа_vvod.txt", "r", encoding="utf-8") as f_in:
    for line in f_in:
        if line.strip():  # пропускаем пустые строки, если они есть
            row = list(map(int, line.split()))
            matrix.append(row)

for row in matrix:
    row.sort()

with open("ФИО_группа_vivod.txt", "w", encoding="utf-8") as f_out:
    for row in matrix:
        f_out.write(" ".join(map(str, row)) + "\n")





#2
matrix = list()

with open("ФИО_группа_vvod.txt", "r", encoding="utf-8") as f_in:
    for line in f_in:
        if line.strip():
            row = list(map(int, line.split()))
            matrix.append(row)

for i in range(len(matrix)):
    min_val = min(matrix[i])
    min_idx = matrix[i].index(min_val)
    
    if min_val % 2 == 0:
        matrix[i][min_idx] = 0
    else:
        matrix[i][min_idx] = 1

with open("ФИО_группа_vivod.txt", "w", encoding="utf-8") as f_out:
    for row in matrix:
        f_out.write(" ".join(map(str, row)) + "\n")
        
