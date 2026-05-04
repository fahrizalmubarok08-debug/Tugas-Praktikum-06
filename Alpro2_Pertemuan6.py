#ProgramMengujiInsertionSort
#MuhammadFahrizalAkbarMubarok
#4Mei2026

def insertion_sort(data):
    count = 0
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0 and data[j] > key:
            count += 1
            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = key

    return data, count


data_hampir = [1, 2, 3, 5, 4, 6]
data_acak = [5, 2, 9, 1, 6, 3]

hasil1, langkah1 = insertion_sort(data_hampir.copy())
hasil2, langkah2 = insertion_sort(data_acak.copy())

print("Data hampir terurut:", hasil1)
print("Jumlah perbandingan:", langkah1)

print("\nData acak:", hasil2)
print("Jumlah perbandingan:", langkah2)