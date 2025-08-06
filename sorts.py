import random
import time

# 10.9 sec
def BubbleSortMy(arr):
    is_sorted = True
    while is_sorted == True:
        is_sorted = False
        for i in range(len(arr)-1):
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                is_sorted = True
    return arr

# 3.7 sec
def BubbleSortHis(arr):
    for i in range(len(arr)-1):
        for j in range(len(arr)-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


def quick_sort(arr):
    if len(arr) <=1:
        return arr
    
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)
# Создаём и сортируем массив ВНЕ функции
arr_ = [random.randint(1, 5000000) for _ in range(100000)]  # Используем списковое включение



start = time.time()
sorted_arr = quick_sort(arr_)  # Сохраняем результат
print(time.time() - start) 
with open('test.txt', 'w') as f:
    f.write(str(list(sorted_arr)))
 



      