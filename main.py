import random


def puzirek(massiv):
    f = True
    while f:
        f = False
        for i in range(len(massiv)-1):
            if massiv[i] > massiv[i+1]:
                massiv[i], massiv[i+1] = massiv[i+1], massiv[i]
                f = True
    return massiv


def viborka(massiv):
    for i in range(len(massiv)):
        low = i
        for j in range(i + 1, len(massiv)):
            if massiv[j] < massiv[low]:
                low = j
        massiv[i], massiv[low] = massiv[low], massiv[i]
    return massiv


def vstavka(massiv):
    for i in range(1, len(massiv)):
        smth = massiv[i]
        j = i - 1
        while j >= 0 and massiv[j] > smth:
            massiv[j + 1] = massiv[j]
            j -= 1
        massiv[j + 1] = smth
    return massiv


def kucha(massiv, size, koren):
    big = koren
    left_child = (2*koren) + 1
    right_child = (2*koren) + 2
    if left_child < size and massiv[left_child] > massiv[big]:
        big = left_child
    if right_child < size and massiv[right_child] > massiv[big]:
        big = right_child
    if big != koren:
        massiv[koren], massiv[big] = massiv[big], massiv[koren]
        kucha(massiv, size, big)

def by_kucha(massiv):
    n = len(massiv)
    for i in range(n, -1, -1):
        kucha(massiv, n, i)
    for i in range(n-1, 0, -1):
        massiv[i], massiv[0] = massiv[0], massiv[i]
        kucha(massiv, i, 0)
    return massiv

size = int(input("Введите размер массива рандомных чисел: "))
a = int(input("Введите начало диапазона для заполнения массива: "))
b = int(input("Введите конец диапазона для заполнения массива: "))
print()
mmm = [random.randint(a, b) for i in range(size)]
print("Ваш рандомный массив:")
print(mmm, "\n")
print("Отсортированный пузырьком массив:")
print(puzirek(mmm), "\n")
print("Отсортированный выборкой массив: ")
print(viborka(mmm), "\n")
print("Отсортированный вставкой массив: ")
print(vstavka(mmm), "\n")
print("Отсортированный кучей массив: ")
print(by_kucha(mmm), "\n")