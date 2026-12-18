#1
def gcd(a, b):
    a = abs(a)
    b = abs(b)
    while b != 0:
        a, b = b, a % b
    return a

A = int(input("Введите A: "))
B = int(input("Введите B: "))
C = int(input("Введите C: "))
D = int(input("Введите D: "))

num = A * D - C * B  
den = B * D          

nod = gcd(num, den)  
num = num // nod
den = den // nod

print("Результат:", num, "/", den)

#2
def print_divisors(n):
    for i in range(1, n + 1):
        if n % i == 0:
            print(i, end=" ")

num = int(input("Введите натуральное число: "))
print("Делители числа:")
print_divisors(num)
