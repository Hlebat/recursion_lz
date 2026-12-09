def sum_del(n, d=1): # рекурсивно считаем сумму делителей
    if d > n // 2: # не может быть, чтобы делитель был больше половины числа
        return 0
    if n % d == 0: # если d делит n, то прибавляем его
        return d + sum_del(n, d + 1)
    return sum_del(n, d + 1)
def is_perfect_number(n): # проверяем, совершенное ли число
    if n <= 1:
        return False 
    return sum_del(n) == n
n = int(input("Введите целое число: "))
res = is_perfect_number(n) # получаем True или False
print("Результат:", res)
if res:
    print("Число совершенное")
else:
    print("Число несовершенное")