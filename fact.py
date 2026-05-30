import time
import sys
# Увеличиваем лимит рекурсии для возможности запуска fact_rec на больших n
sys.setrecursionlimit(200000)

def fact_rec(n):
    """Рекурсивное вычисление факториала."""
    if n <= 1:
        return 1
    return n * fact_rec(n - 1)

def fact_it(n):
    """Итерационное вычисление факториала."""
    a = 1
    for i in range(2, n + 1):
        a *= i
    return a

if __name__ == '__main__':
    try:
        # Краткий запрос ввода
        n = int(input("n (1-100000): "))

        if not (1 <= n <= 100000):
            print("Ошибка: число должно быть в диапазоне [1, 100000]")
        else:
            # Замер времени рекурсии
            start = time.perf_counter()
            fact_rec(n)
            time_rec = time.perf_counter() - start

            # Замер времени итерации
            start = time.perf_counter()
            fact_it(n)
            time_it = time.perf_counter() - start

            # Минимальный вывод результатов замеров
            print(f"Rec: {time_rec:.6f} sec")
            print(f"Iter: {time_it:.6f} sec")

    except ValueError:
        print("Ошибка: введите целое число")
    except RecursionError:
        print("Ошибка: превышена глубина рекурсии")
    except Exception as e:
        print(f"Ошибка: {e}")


"""1) Вычисление факториала



Реализуйте рекурсивную (fact_rec) и итерационную (fact_it) функции вычисления факториала целого положительного числа n. Сравните скорость работы реализованных функций, результат сравнения приведите в комментарии в файле с программой. Для измерения времени выполнения можно использовать модули `time` или `timeit`. Функцией math.factorial пользоваться нельзя.

Ограничения:

1⩽n⩽105
 

Название файла: fact.py"""