import math

class Complex(object):
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary
        
    def __add__(self, no):
        # Сложение: (a + bi) + (c + di) = (a+c) + (b+d)i
        return Complex(self.real + no.real, self.imaginary + no.imaginary)
        
    def __sub__(self, no):
        # Вычитание: (a + bi) - (c + di) = (a-c) + (b-d)i
        return Complex(self.real - no.real, self.imaginary - no.imaginary)
                
    def __mul__(self, no):
        # Умножение: (a + bi) * (c + di) = (ac - bd) + (ad + bc)i
        real_part = self.real * no.real - self.imaginary * no.imaginary
        imag_part = self.real * no.imaginary + self.imaginary * no.real
        return Complex(real_part, imag_part)
        
    def __truediv__(self, no):
        # Деление: (a + bi) / (c + di) = [(ac + bd) + (bc - ad)i] / (c^2 + d^2)
        denominator = no.real**2 + no.imaginary**2
        if denominator == 0:
            # Защита от деления на ноль, хотя в задачах такого обычно не дают
            return Complex(0, 0)
            
        real_part = (self.real * no.real + self.imaginary * no.imaginary) / denominator
        imag_part = (self.imaginary * no.real - self.real * no.imaginary) / denominator
        return Complex(real_part, imag_part)
        
    def mod(self):
        # Модуль: |a + bi| = sqrt(a^2 + b^2). Мнимая часть результата всегда 0.
        modulus = math.sqrt(self.real**2 + self.imaginary**2)
        return Complex(modulus, 0)
        
    def __str__(self):
        # Форматирование вывода с точностью до 2 знаков
        if self.imaginary == 0:
            result = "%.2f+0.00i" % (self.real)
        elif self.real == 0:
            if self.imaginary >= 0:
                result = "0.00+%.2fi" % (self.imaginary)
            else:
                result = "0.00-%.2fi" % (abs(self.imaginary))
        elif self.imaginary > 0:
            result = "%.2f+%.2fi" % (self.real, self.imaginary)
        else:
            result = "%.2f-%.2fi" % (self.real, abs(self.imaginary))
        return result

if __name__ == '__main__':
    try:
        # Чтение первого числа
        c = map(float, input().split())
        # Чтение второго числа
        d = map(float, input().split())
        
        x = Complex(*c)
        y = Complex(*d)
        
        # Вычисление и вывод результатов
        # x+y, x-y, x*y, x/y, mod(x), mod(y)
        print(*map(str, [x+y, x-y, x*y, x/y, x.mod(), y.mod()]), sep='\n')
    except (ValueError, EOFError, ZeroDivisionError):
        pass

"""15) Комплексные числа

Для этого задания вам даны два комплексных числа, и вы должны вывести результат их сложения, вычитания, умножения, деления и операции вычисления модуля. Действительная и мнимая части должны быть представлены с точностью до двух знаков после запятой. Вам дана заготовка кода в файле complex_numbers.py -- заполните недостающие фрагменты.

Формат ввода:

Одна строка ввода: действительная и мнимая части числа, разделенные пробелом.

Формат вывода:

Для двух комплексных чисел C и D выходные данные должны быть в следующей последовательности в отдельных строках:

* C + D, 

* C - D,

* C * D,

* C/D,

* mod(C),

* mod(D).

Для комплексных чисел с ненулевой действительной (A) и комплексной (B) частью выходные данные должны быть в следующем формате: A + Bi. Знак "+" должен быть заменён на "-", если B < 0.

Для комплексных чисел с нулевой комплексной частью (B), т.е. действительных чисел, выходные данные должны быть в формате: A + 0.00i.

Для комплексных чисел, где действительная часть (A) равна нулю, а комплексная часть (B) ненулевая, выходные данные должны быть: 0.00 + Bi.

Пример ввода:

2 1

5 6



Пример вывода:

7.00+7.00i

-3.00-5.00i

4.00+17.00i

0.26-0.11i

2.24+0.00i

7.81+0.00i

Название файла: complex_numbers.py"""