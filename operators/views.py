from django.shortcuts import render
from .oop_classes import Number, Fraction, Library, Date

def oop_dashboard(request):
    # 1. Тест Числа
    n1 = Number(10)
    n2 = Number(5)
    num_results = {
        "add": n1 + n2,
        "sub": n1 - n2,
        "mul": n1 * n2,
        "div": n1 / n2,
    }

    # 2. Тест Дробей
    f1 = Fraction(1, 3)
    f2 = Fraction(1, 6)
    fraction_results = {
        "f1": f1, "f2": f2,
        "add": f1 + f2,
        "sub": f1 - f2,
        "mul": f1 * f2,
        "div": f1 / f2,
    }

    # 3. Тест Библиотеки
    lib1 = Library("Центральная", "ул. Шевченко, 1", 5000)
    lib2 = Library("Детская", "ул. Франко, 12", 3500)
    
    # Операции изменения количества
    lib_added = lib1 + 500  # новый объект
    lib1 += 200            # инкремент на месте
    
    lib_compare = {
        "lib1_count": lib1.books_count,
        "lib2_count": lib2.books_count,
        "lt": lib1 < lib2,
        "gt": lib1 > lib2,
        "eq": lib1 == lib2,
    }

    # 4. Тест Даты
    d1 = Date(30, 5, 2026)
    d2 = Date(15, 5, 2026)
    
    date_results = {
        "d1": d1, "d2": d2,
        "diff_days": d1 - d2,        # разница дат
        "date_plus_10": d1 + 10,     # увеличение даты
    }

    context = {
        "num_results": num_results,
        "fraction_results": fraction_results,
        "lib1": lib1, "lib2": lib2, "lib_added": lib_added, "lib_compare": lib_compare,
        "date_results": date_results,
    }
    
    return render(request, "operators/dashboard.html", context)