n = int(input("Введите число n: "))

total = 0
for i in range(1, n + 1):
    total += i ** 3

print("Сумма кубов:", total)
