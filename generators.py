import time

'''def even_numbers(n):
    return (x for x in range(n+1) if x % 2 == 0)  # Круглые скобки → генератор

evens = even_numbers(10)
print(next(evens)) # [0, 2, 4, 6, 8, 10]
print(next(evens)) # [0, 2, 4, 6, 8, 10]'''

'''start = time.time()
# Плохо (тратит память):
all_evens = [x for x in range(100_000_000) if x % 2 == 0]
stop = time.time() - start 
print(stop)

start = time.time()
# Хорошо (генерирует на лету):
all_evens = (x for x in range(100_000_000) if x % 2 == 0)
stop = time.time() - start 
print(stop)'''


'''def fibonacci(n):
    a, b = 0, 1
    while b < n:
        yield b
        b, a = a+b, b
   
fib = fibonacci(20)
print(list(fib))'''


def sliding_window(text, n):
    for i in range(len(text) - n + 1):
        yield tuple(letter for letter in text[i:i+n])

text = "abcdef"
for window in sliding_window(text, 3):
    print(window)
