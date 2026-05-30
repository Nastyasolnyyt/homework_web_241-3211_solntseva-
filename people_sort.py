import operator

def person_lister(f):
    def inner(people):
        # Сортируем список людей по возрасту (индекс 2)
        # sorted() стабилен, поэтому люди одного возраста останутся в порядке ввода
        people_sorted = sorted(people, key=lambda person: int(person[2]))
        
        # Применяем функцию форматирования f и превращаем map в список
        return list(map(f, people_sorted))
        
    return inner

@person_lister
def name_format(person):
    # person - это список: [Имя, Фамилия, Возраст, Пол]
    return ("Mr. " if person[3] == "M" else "Ms. ") + person[0] + " " + person[1]

if __name__ == '__main__':
    try:
        # Читаем количество человек N
        n_input = input("Введите количество человек (1-10): ")
        if not n_input.strip():
            raise ValueError("Пустой ввод количества человек")
            
        n = int(n_input)

        # ПРОВЕРКА ОГРАНИЧЕНИЯ 1 <= N <= 10
        if n < 1 or n > 10:
            raise ValueError(f"Ошибка: Количество человек N должно быть от 1 до 10. Введено: {n}")

        people = []
        print(f"Введите данные для {n} человек (Формат: Имя Фамилия Возраст Пол):")
        
        for i in range(n):
            line = input().split()
            
            # Проверка количества элементов в строке
            if len(line) != 4:
                raise ValueError(f"Ошибка в строке {i+1}: ожидается 4 поля (Имя Фамилия Возраст Пол), получено {len(line)}")
            
            name, surname, age_str, gender = line
            
            # Проверка возраста (должно быть числом)
            try:
                age = int(age_str)
                if age < 0:
                    raise ValueError(f"Ошибка в строке {i+1}: возраст не может быть отрицательным ({age})")
            except ValueError:
                raise ValueError(f"Ошибка в строке {i+1}: возраст должен быть целым числом, а не '{age_str}'")
            
            # Проверка пола
            if gender not in ['M', 'F']:
                raise ValueError(f"Ошибка в строке {i+1}: пол должен быть 'M' или 'F', получено '{gender}'")
            
            people.append([name, surname, age_str, gender])
        
        # Вызов декорированной функции
        result = name_format(people)
        
        # Вывод результата
        print("\nОтсортированный список:")
        print(*result, sep='\n')
        
    except ValueError as e:
        print(f"Ошибка ввода данных: {e}")
    except EOFError:
        print("Ошибка: Внезапное завершение ввода.")
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")

'''14) Сортировка списка

Вам предоставляется некоторая информация о людях. Для каждого человека в вашем распоряжении есть имя, фамилия, возраст и пол. Выведите их имена в определенном формате (см. ниже), отсортируйте список по возрасту в порядке возрастания, т.е. имя самого младшего человека должно быть напечатано первым. Для двух человек одного возраста выведите их в порядке ввода. Вам дана заготовка кода в файле people_sort.py -- заполните недостающие фрагменты.

Формат ввода: 

Первая строка содержит целое число N, количество человек. Следующие N строк содержат разделенные пробелом значения имени, фамилии, возраста и пола соответственно.

Формат вывода:

Выведите имена в отдельных строках в приведённом ниже формате в порядке возрастания возраста.

Пример формата вывода: для "Henry Davids" вывод должен быть "Mr. Henry Davids", для "Mary George" вывод должен быть "Ms. Mary George".

Ограничения:

1⩽N⩽10

Пример ввода:

3

Mike Thomson 20 M

Robert Bustle 32 M

Andria Bustle 30 F

Пример вывода:

Mr. Mike Thomson

Ms. Andria Bustle

Mr. Robert Bustle

Название файла: people_sort.py'''