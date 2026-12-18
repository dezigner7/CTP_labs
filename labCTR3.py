a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
c = int(input("Введите третье число: "))

total = 0
count = 0  
if 1 <= a <= 3:
    print(a)
    total += a
    count += 1

if 1 <= b <= 3:
    print(b)
    total += b
    count += 1

if 1 <= c <= 3:
    print(c)
    total += c
    count += 1

if count > 0:
    print("Среднее арифметическое:", total / count)
else:
    print("Подходящих чисел нет")
