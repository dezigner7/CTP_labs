#Блок А
def print_digits_reverse(n):
    print(n % 10, end=" ")
    if n >= 10:
        print_digits_reverse(n // 10)

n = int(input("Введите натуральное число N: "))
print_digits_reverse(n)

#Блок Б
def is_prime(n, d=2):
    if d * d > n:
        return True
    if n % d == 0:
        return False
    return is_prime(n, d + 1)

n = int(input("\nВведите натуральное число n > 1: "))

if is_prime(n):
    print("YES")
else:
    print("NO")
