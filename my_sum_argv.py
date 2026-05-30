import sys

def my_sum_argv(*args):
    return sum(args)

if __name__ == '__main__':
    
    args = sys.argv[1:]
    
    if not args:
        print(0)
    else:
        
        numbers = []
        for arg in args:
            try:
                num = float(arg)
                if num.is_integer():
                    numbers.append(int(num))
                else:
                    numbers.append(num)
            except ValueError:
                print(f"Ошибка: '{arg}' не является числом", file=sys.stderr)
                sys.exit(1)
        
        result = my_sum_argv(*numbers)
        print(result)

"""6) Аргументы командной строки



Перепишите программу из 5-й задачи таким образом, чтобы числа для сложения передавались при вызове программы как аргументы командной строки, а результат выводился на стандартный поток вывода.

Название файла: my_sum_argv.py

Пример вызова: python3 my_sum_argv.py 1 2 3 4 5

Пример вывода:

15"""