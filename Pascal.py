def pasc(n):
    if n == 1: 
        return [[1]] # создаем первую строку треугольника
    prev = pasc(n - 1) #получаем треугольник на один уровень меньше
    last = prev[-1]
    new = [1] # создаем новую строку, начинаем с 1
    for i in range(len(last) - 1):
        new.append(last[i] + last[i + 1])
    new.append(1)
    prev.append(new)
    return prev
n = int(input("Введите количество уровней (n): "))
for r in pasc(n):
    print(r)