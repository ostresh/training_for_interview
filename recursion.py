
'''def bin_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return bin_search(arr, target, mid+1, high)
    else:
        return bin_search(arr, target, low, mid-1)

arr = [1,2,3,4,5,6]

print(bin_search(arr, 3))'''


def digit_sum(n):
    if n < 10:  # Проще: если число из одной цифры
        return n
    return n % 10 + digit_sum(n // 10)  # Без аккумулятора
    
    

print(digit_sum(123))  # 6 (1+2+3)
print(digit_sum(45))   # 9 (4+5)
print(digit_sum(10))   # 1 (1+0)

'''def factorial(n, acc=1):
    if n == 0:
        return acc
    return factorial(n - 1, acc * n)  # Аккумулятор хранит произведение'''
    
    
