import sys
import os

def print_str(name):
    try:
        with open(name, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f):
                if i >= 5:
                    break
                print(line, end='') 
    except Exception as e:
        pass


def file_search(directory, name):
    for root,dirs,files in os.walk(directory):
        if name in files:
            full_path = os.path.join(root, name)
            print_str(full_path)
            return True
        return False

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(1)
    
    directory = sys.argv[1]
    name = sys.argv[2]

    if not os.path.isdir(directory):
        print(f"Ошибка: '{directory}' не является директорией", file=sys.stderr)
        sys.exit(1)

    found = file_search(directory, name)
    if not found:
        print(f"Файл {name} не найден")



"""
8) Рекурсивный поиск файла



Напишите программу, которая в качестве аргумента командной строки принимает имя файла и осуществляет рекурсивный поиск указанного файла относительно директории, в которой находится файл с программой. Если файл найден -- вывести первые 5 строк, в противном случае -- вывести сообщение "Файл {название_файла} не найден".

Подсказка: если вы пишете рекурсивную функцию, то после рекурсивного вызова нужно возвращаться в родительский каталог при помощи os.chdir(".."). Другой вариант решения задачи: воспользоваться функцией os.walk.

Название файла: file_search.py

"""