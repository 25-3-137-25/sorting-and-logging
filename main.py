import random

size = int(input("Введите размер массива рандомных чисел: "))
a = int(input("Введите начало диапазона для заполнения массива: "))
b = int(input("Введите конец диапазона для заполнения массива: "))
print()
mmm = [random.randint(a, b) for i in range(size)]
print("Ваш рандомный массив:")
print(mmm)
print()
def puzirek(massiv):
    f = True
    while f:
        f = False
        for i in range(len(massiv)-1):
            if massiv[i] > massiv[i+1]:
                massiv[i], massiv[i+1] = massiv[i+1], massiv[i]
                f = True
    return massiv
print("Отсортированный пузырьком массив:")
print(puzirek(mmm))

