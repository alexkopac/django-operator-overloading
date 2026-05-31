import math
from datetime import datetime, timedelta

# ================= ЗАДАНИЕ 1: Класс Число =================
class Number:
    def __init__(self, value: float):
        self.value = value

    def __add__(self, other):
        val = other.value if isinstance(other, Number) else other
        return Number(self.value + val)

    def __sub__(self, other):
        val = other.value if isinstance(other, Number) else other
        return Number(self.value - val)

    def __mul__(self, other):
        val = other.value if isinstance(other, Number) else other
        return Number(self.value * val)

    def __truediv__(self, other):
        val = other.value if isinstance(other, Number) else other
        if val == 0: raise ZeroDivisionError("Деление на ноль!")
        return Number(self.value / val)

    def __str__(self):
        return str(self.value)


# ================= ЗАДАНИЕ 2: Класс Дробь =================
class Fraction:
    def __init__(self, numerator: int, denominator: int):
        if denominator == 0:
            raise ValueError("Знаменатель не может быть равен нулю.")
        # Сокращаем дробь сразу при создании
        g = math.gcd(numerator, denominator)
        self.num = numerator // g
        self.den = denominator // g

    def __add__(self, other):
        new_num = self.num * other.den + other.num * self.den
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    def __sub__(self, other):
        new_num = self.num * other.den - other.num * self.den
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    def __mul__(self, other):
        return Fraction(self.num * other.num, self.den * other.den)

    def __truediv__(self, other):
        return Fraction(self.num * other.den, self.den * other.num)

    def __str__(self):
        return f"{self.num}/{self.den}"


# ================= ЗАДАНИЕ 3: Класс Библиотека =================
class Library:
    def __init__(self, name: str, address: str, books_count: int):
        self.name = name
        self.address = address
        self.books_count = books_count

    # Операторы + и - (возвращают новый объект)
    def __add__(self, value: int):
        return Library(self.name, self.address, self.books_count + value)

    def __sub__(self, value: int):
        return Library(self.name, self.address, self.books_count - value)

    # Операторы += и -= (изменяют текущий объект)
    def __iadd__(self, value: int):
        self.books_count += value
        return self

    def __isub__(self, value: int):
        self.books_count -= value
        return self

    # Операторы сравнения (по количеству книг)
    def __lt__(self, other): return self.books_count < other.books_count
    def __gt__(self, other): return self.books_count > other.books_count
    def __le__(self, other): return self.books_count <= other.books_count
    def __ge__(self, other): return self.books_count >= other.books_count
    def __eq__(self, other): return self.books_count == other.books_count
    def __ne__(self, other): return self.books_count != other.books_count

    def __str__(self):
        return f"Библиотека '{self.name}' ({self.books_count} книг)"


# ================= ЗАДАНИЕ 4: Класс Дата =================
class Date:
    def __init__(self, day: int, month: int, year: int):
        self.dt = datetime(year, month, day)

    # Разница между датами (возвращает количество дней)
    def __sub__(self, other):
        if isinstance(other, Date):
            return abs((self.dt - other.dt).days)
        return NotImplemented

    # Увеличение даты на N дней
    def __add__(self, days: int):
        if isinstance(days, int):
            new_dt = self.dt + timedelta(days=days)
            return Date(new_dt.day, new_dt.month, new_dt.year)
        return NotImplemented

    def __str__(self):
        return self.dt.strftime("%d.%m.%Y")