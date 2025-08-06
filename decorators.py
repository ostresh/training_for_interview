
'''def uppercase(func):
    def wrapper():
    
        text = str(func()).upper()
        return text    
        
    return wrapper
    
@uppercase
def say_hello():
    return "Hello, World!"

print(say_hello())'''

'''def repeat(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            list = []
            for _ in range (n):
                list.append(func(*args, **kwargs))
            return list
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    return f"Привет, {name}!"

print(greet("Анна"))'''

def cached(func):
    cache = {}  # Словарь для хранения результатов

    def wrapper(*args):
        if args in cache:  # Если результат уже есть в кеше
            # print("Достаю из кеша!")
            return cache[args]
        # Если нет — вычисляем и сохраняем
        result = func(*args)
        cache[args] = result
        print(cache)
        # print("Вычисляю и сохраняю...")
        return result
    return wrapper

@cached
def calculate(x):
    return x * 2

print(calculate(3))  # Вычисляю и сохраняю... → 6
print(calculate(4))
