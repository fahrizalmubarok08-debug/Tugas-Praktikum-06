#ProgramPerbandinganFungsiSorting
#MuhammadFahrizalAkbarMubarok
#4Mei2026

import random

def bubble(data):
    banding = 0
    n = len(data)
    for i in range(n):
        for j in range(n - i - 1):
            banding += 1
            if data[j] > data[j + 1]:
                temp = data[j]
                data[j] = data[j + 1]
                data[j + 1] = temp
    return banding


def selection(data):
    banding = 0
    n = len(data)
    for i in range(n):
        min = i
        for j in range(i + 1, n):
            banding += 1
            if data[j] < data[min]:
                min = j
        temp = data[i]
        data[i] = data[min]
        data[min] = temp
    return banding


def insertion(data):
    banding = 0
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0:
            banding += 1
            if data[j] > key:
                data[j + 1] = data[j]
                j -= 1
            else:
                break

        data[j + 1] = key
    return banding


# ===== DATA =====
data6 = [random.randint(1, 100) for _ in range(6)]
data10 = [random.randint(1, 100) for _ in range(10)]
data20 = [random.randint(1, 100) for _ in range(20)]


# ===== PROSES & OUTPUT =====
print("Data 6:", data6)
print("Bubble:", bubble(data6.copy()))
print("Selection:", selection(data6.copy()))
print("Insertion:", insertion(data6.copy()))

print("\nData 10:", data10)
print("Bubble:", bubble(data10.copy()))
print("Selection:", selection(data10.copy()))
print("Insertion:", insertion(data10.copy()))

print("\nData 20:", data20)
print("Bubble:", bubble(data20.copy()))
print("Selection:", selection(data20.copy()))
print("Insertion:", insertion(data20.copy()))