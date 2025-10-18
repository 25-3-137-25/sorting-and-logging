import random
import logging
logging.basicConfig(level=logging.INFO, filename="py_log.log",filemode="w", format="%(asctime)s %(levelname)s %(message)s")
from colors import *

def puzirek(massiv, drawData):
    logging.warning("puzirek started \n")
    f = True
    while f:
        f = False
        for i in range(len(massiv)-1):
            if massiv[i] > massiv[i+1]:
                massiv[i], massiv[i+1] = massiv[i+1], massiv[i]
                f = True
                drawData(massiv, [YELLOW if x == i or x == i + 1 else BLUE for x in range(len(massiv))])
    drawData(massiv, [BLUE for x in range(len(massiv))])
    logging.info("puzirek ended \n")
    return massiv



def viborka(massiv, drawData):
    logging.warning("viborka started \n")
    for i in range(len(massiv)):
        low = i
        for j in range(i + 1, len(massiv)):
            if massiv[j] < massiv[low]:
                low = j
        massiv[i], massiv[low] = massiv[low], massiv[i]
        drawData(massiv, [YELLOW if x == low or x == i else BLUE for x in range(len(massiv))])
    logging.info("viborka ended \n")
    drawData(massiv, [BLUE for x in range(len(massiv))])
    return massiv


def vstavka(massiv, drawData):
    logging.warning("vstavka started \n")
    for i in range(1, len(massiv)):
        smth = massiv[i]
        j = i - 1
        while j >= 0 and massiv[j] > smth:
            massiv[j + 1] = massiv[j]
            j -= 1
        drawData(massiv, [YELLOW if x == i or x == j else BLUE for x in range(len(massiv))])
        massiv[j + 1] = smth
    logging.info("vstavka ended \n")
    drawData(massiv, [BLUE for x in range(len(massiv))])
    return massiv


def kucha(massiv, size, koren, drawData):
    big = koren
    left = (2*koren) + 1
    right = (2*koren) + 2
    if left < size and massiv[left] > massiv[big]:
        big = left
    if right < size and massiv[right] > massiv[big]:
        big = right
    if big != koren:
        massiv[koren], massiv[big] = massiv[big], massiv[koren]
        kucha(massiv, size, big, drawData)

def by_kucha(massiv, drawData):
    logging.warning("kucha started \n")
    n = len(massiv)
    for i in range(n, -1, -1):
        kucha(massiv, n, i, drawData)
    for i in range(n-1, 0, -1):
        massiv[i], massiv[0] = massiv[0], massiv[i]
        kucha(massiv, i, 0, drawData)
        drawData(massiv, [YELLOW if x == i else BLUE for x in range(n)])
    logging.info("kucha ended \n")
    drawData(massiv, [BLUE for x in range(len(massiv))])
    return massiv


def merge(data, start, mid, end, drawData):
    p = start
    q = mid + 1
    tempArray = []

    for i in range(start, end+1):
        if p > mid:
            tempArray.append(data[q])
            q+=1
        elif q > end:
            tempArray.append(data[p])
            p+=1
        elif data[p] < data[q]:
            tempArray.append(data[p])
            p+=1
        else:
            tempArray.append(data[q])
            q+=1

    for p in range(len(tempArray)):
        data[start] = tempArray[p]
        start += 1

def merge_sort(data, start, end, drawData):
    if start < end:
        mid = int((start + end) / 2)
        merge_sort(data, start, mid, drawData)
        merge_sort(data, mid+1, end, drawData)

        merge(data, start, mid, end, drawData)

        drawData(data, [PURPLE if x >= start and x < mid else YELLOW if x == mid
                        else DARK_BLUE if x > mid and x <=end else BLUE for x in range(len(data))])

    drawData(data, [BLUE for x in range(len(data))])

def hoara(massiv, low, high, drawData):
    pivot = massiv[(low + high) // 2]
    i = low - 1
    j = high + 1
    while True:
        i += 1
        while massiv[i] < pivot:
            i += 1
        j -= 1
        while massiv[j] > pivot:
            j -= 1
        if i >= j:
            return j
        massiv[i], massiv[j] = massiv[j], massiv[i]

def fast(massiv, drawData):
    logging.warning("fast sort started \n")
    def idk(items, low, high):
        if low < high:
            k = hoara(items, low, high, drawData)
            idk(items, low, k)
            idk(items, k + 1, high)
            drawData(massiv, [PURPLE if x >= low and x < k else YELLOW if x == k
            else DARK_BLUE if x > k and x <= high else BLUE for x in range(len(massiv))])
    idk(massiv, 0, len(massiv) - 1)
    logging.info("fast sort ended \n")
    drawData(massiv, [BLUE for x in range(len(massiv))])
    return massiv