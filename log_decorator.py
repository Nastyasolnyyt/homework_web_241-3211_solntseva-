import functools
import datetime
import os

def function_logger(filepath):
    """
    Декоратор, который логирует информацию о вызове функции в указанный файл.
    
    Аргументы:
        filepath (str): Путь к файлу лога.
        
    Формат лога:
        1. Название функции
        2. Время начала (yyyy-mm-dd HH:MM:SS.ffffff)
        3. Позиционные аргументы (кортеж)
        4. Возвращаемое значение (или '-')
        5. Время конца (yyyy-mm-dd HH:MM:SS.ffffff)
        6. Время выполнения (timedelta)
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 1. Фиксируем время начала
            start_time = datetime.datetime.now()
            
            # 2. Вызываем функцию и получаем результат
            try:
                result = func(*args, **kwargs)
            except Exception as e:
                result = f"Exception: {e}"
            
            # 3. Фиксируем время конца
            end_time = datetime.datetime.now()
            
            # 4. Вычисляем длительность
            duration = end_time - start_time
            
            # 5. Формируем данные для записи
            # Форматируем время так, как показано в примере (с микросекундами)
            start_str = start_time.strftime("%Y-%m-%d %H:%M:%S.%f")
            end_str = end_time.strftime("%Y-%m-%d %H:%M:%S.%f")
            
            # Если результата нет (None), пишем '-', иначе сам результат
            log_result = result if result is not None else '-'
            
            # 6. Записываем в файл (режим 'a' создает файл или добавляет в конец)
            with open(filepath, 'a', encoding='utf-8') as f:
                f.write(f"{func.__name__}\n")
                f.write(f"{start_str}\n")
                f.write(f"{args}\n")
                # Ключевые аргументы в задании упомянуты ("в виде словаря"), 
                # но в примере вывода их нет. Обычно их пишут следом за позиционными.
                # Однако, строго следуя примеру вывода в задании, там только кортеж args.
                # Если нужно логировать и kwargs, раскомментируйте строку ниже:
                # f.write(f"{kwargs}\n") 
                
                f.write(f"{log_result}\n")
                f.write(f"{end_str}\n")
                f.write(f"{duration}\n")
                # Добавляем пустую строку для разделения записей, если нужно (опционально)
                # f.write("\n") 
            
            return result
            
        return wrapper
    return decorator

# Пример использования (как в задании)
if __name__ == '__main__':
    # Удалим старый лог для чистоты эксперимента, если он есть
    if os.path.exists('test.log'):
        os.remove('test.log')

    @function_logger('test.log')
    def greeting_format(name):
        return f'Hello, {name}!'

    @function_logger('test.log')
    def add_numbers(a, b):
        return a + b

    @function_logger('test.log')
    def no_return():
        pass

    # Вызовы функций
    greeting_format('John')
    add_numbers(5, 10)
    no_return()

    print("Логирование завершено. Проверьте файл test.log")
    
    # Вывод содержимого файла в консоль для проверки
    print("\nСодержимое test.log:")
    with open('test.log', 'r', encoding='utf-8') as f:
        print(f.read())

'''Название файла: circle_square_mk.py

17) Декоратор для логирования 

Напишите декоратор function_logger, который принимает в качестве аргумента путь к файлу. Если данный декоратор добавить к функции, то в указанный файл будет логироваться информация вида:

* Название функции,

* Время вызова функции (в формате yyyy-mm-dd HH:MM:SS),

* Входящие аргументы (при наличии: в виде кортежа -- позиционные, в виде словаря -- ключевые),

* Возвращаемое значение (если есть, если нет то логировать '-')

* Время завершения работы функции (в формате yyyy-mm-dd HH:MM:SS)

* Время работы функции (в секундах).

При отсутствии указанного файла он должен быть создан, в противном случае логи должны добавляться в конец файла.

Пример использования:

@function_logger('test.log')

def greeting_format(name):

    return f'Hello, {name}!'

greeting_format('John')

Пример содержимого файла test.log:

greeting_format

2024-02-19 16:00:12.670738

('John',)

Hello, John!

2024-02-19 16:00:12.670741

0:00:00.000003

Название файла: log_decorator.py

Замечание: тесты к этой задаче являются опциональными. При написании тестов вам может быть полезна библиотека FreezeGun.



'''