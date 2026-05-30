import time

def process_list(arr):
    """
    Обработка списка с использованием list comprehension.
    Логика: четные числа возводятся в квадрат, нечетные — в куб.
    
    Ограничение: 1 <= len(arr) <= 1000
    """
    if not (1 <= len(arr) <= 1000):
        raise ValueError(f"Длина списка должна быть от 1 до 1000. Текущая длина: {len(arr)}")
    
    return [i**2 if i % 2 == 0 else i**3 for i in arr]

def process_list_gen(arr):
    """
    Функция-генератор с аналогичной функциональностью.
    """
    if not (1 <= len(arr) <= 1000):
        raise ValueError(f"Длина списка должна быть от 1 до 1000. Текущая длина: {len(arr)}")
        
    for i in arr:
        yield i**2 if i % 2 == 0 else i**3 

def process_list_original(arr):
    """
    Оригинальная функция (для сравнения скорости).
    """
    if not (1 <= len(arr) <= 1000):
        raise ValueError(f"Длина списка должна быть от 1 до 1000. Текущая длина: {len(arr)}")

    result = []
    for i in arr:
        if i % 2 == 0:
            result.append(i**2)
        else:
            result.append(i**3)
    return result

if __name__ == '__main__':
    # Создаем тестовый массив максимальной длины (1000 элементов) для проверки ограничений и скорости
    test_arr = list(range(1, 1001)) 
    
    try:
        print(f"Тестирование на списке длиной: {len(test_arr)}")

        # Замер List Comprehension
        start = time.perf_counter()
        result_comp = process_list(test_arr)
        time_comp = time.perf_counter() - start

        # Замер Оригинальной функции (цикл + append)
        start = time.perf_counter()
        result_orig = process_list_original(test_arr)
        time_orig = time.perf_counter() - start

        # Замер Генератора (с приведением к списку для честного сравнения результата)
        start = time.perf_counter()
        result_gen = list(process_list_gen(test_arr))
        time_gen = time.perf_counter() - start

        # Проверка корректности результатов
        assert result_comp == result_orig == result_gen, "Результаты вычислений не совпадают!"

        print("\n--- Результаты замера времени ---")
        print(f"List comprehension:   {time_comp:.6f} сек")
        print(f"Оригинальная функция: {time_orig:.6f} сек")
        print(f"Генератор (+list):    {time_gen:.6f} сек")

        # Определение победителя
        min_time = min(time_comp, time_orig, time_gen)
        if min_time == time_comp:
            print("\n-> Победитель: List comprehension (самый быстрый)")
        elif min_time == time_orig:
            print("\n-> Победитель: Оригинальная функция")
        else:
            print("\n-> Победитель: Генератор")

    except ValueError as e:
        print(f"Ошибка ограничения: {e}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


"""
4) Обработка списка



В файле process_list.py приведён код функции обработки данных списка (arr).

Перепишите приведённую функцию с использованием list comprehension. Реализуйте функцию-генератор с аналогичной функциональностью (process_list_gen). Сравните скорость работы реализованных функций, результат сравнения приведите в комментарии в файле с программой.

Ограничения:

1⩽len(arr)⩽103ы
 

Название файла: process_list.py"""