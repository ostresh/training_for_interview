'''import math

class Vector:
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def __len__(self):
        return self.x + self.y
    
    def __str__(self):
        return f'Вектор ({self.x}, {self.y})'
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __eq__(self, other):
        if (math.hypot(self.x, self.y) == math.hypot(other.x, other.y)):
            return True
        else: return False
    
    def __lt__(self, other):
        if (math.hypot(self.x, self.y) < math.hypot(other.x, other.y)):
            return True
        else: return False
        
    def __ge__(self, other):
        if (math.hypot(self.x, self.y) >= math.hypot(other.x, other.y)):
            return True
        else: return False
    
v1 = Vector(3, 4)  # Длина = 5
v2 = Vector(1, 1)  # Длина ≈ 1.41
print(v1 == v2)  # False
print(v1 > v2)   # True
'''


'''class StringUtils:
    def __init__(self, text: str):
        self.text = text

    @staticmethod
    def is_palindrome(text: str) -> bool:
        slice1 = text[:(len(text)//2)+1:]
        slice2_reverse = text[(len(text)//2)::][::-1]
        if slice1 == slice2_reverse: return True
        else: return False

    @staticmethod
    def count_vowels(text: str) -> int:
        arr_vowels= ["a", "e", "i", "o", "u", "y"]
        text = text.lower()
        return len(list([el for el in text if el in arr_vowels]))

    @classmethod
    def from_file(cls, filename: str):
        with open(filename, "r") as f:
            text_in_file = f.read()
        return cls(text_in_file)

    @classmethod
    def from_list(cls, words: list):
        return cls(" ".join(words))

    def reverse(self) -> str:
        return self.text[::-1]  # Готовый пример
    
    
# Статические методы (вызываются от класса)
print(StringUtils.is_palindrome("радар"))  # True
print(StringUtils.count_vowels("Hello WORLdo")) 

# # Методы класса (альтернативные конструкторы)
utils1 = StringUtils.from_file("classes.txt")  # Читает файл
utils2 = StringUtils.from_list(["A", "B"])  # "A B"
print(utils2)

# # Обычный метод
# print(utils1.reverse())  # "dlroW olleH" (если text = "Hello World")'''

'''class PositiveNumber:
    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError("Число должно быть положительным")
        instance.__dict__[self.name] = value

    def __set_name__(self, owner, name):
        self.name = name

class Product:
    price = PositiveNumber()  # Дескриптор для цены
    weight = PositiveNumber()  # Дескриптор для веса

    def __init__(self, name, price, weight):
        self.name = name
        self.price = price
        self.weight = weight'''
        
        
# инкапсуляция
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Приватный атрибут (__)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):  # Геттер
        return self.__balance

account = BankAccount(1000)
account.deposit(500)
print(account.get_balance())  # 1500
# print(account.__balance)  # Ошибка! Нельзя обратиться напрямую.

# полиморфизм
class Animal:
    def speak(self):
        raise NotImplementedError("Должен быть переопределён")

class Dog(Animal):
    def speak(self):  # Переопределение метода
        return "Гав!"

class Cat(Animal):
    def speak(self):  # Переопределение метода
        return "Мяу!"

def animal_sound(animal: Animal):  # Функция работает с ЛЮБЫМ Animal
    print(animal.speak())

# Все эти объекты используют один интерфейс .speak()
animals = [Dog(), Cat(), Dog()]

for animal in animals:
    animal_sound(animal)

