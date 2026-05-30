def show_employee(name, salary=100000):
    return f"{name}: {salary} ₽"

if __name__ == '__main__':
    try:
        name = input()
        salary_input = input()
        if salary_input.strip():
            salary = int(salary_input)
            print(show_employee(name, salary))
        else:
            # Если вторая строка пустая, используем значение по умолчанию
            print(show_employee(name))
    except (ValueError, EOFError):
        pass

"""
2) Данные сотрудника



Реализуйте функцию show_employee, принимающую в качестве аргументов имя сотрудника (name) и величину его заработной платы (salary) и возвращающую строку с данными в следующем формате: "Иванов Иван Иванович: 30000 ₽". В случае, если значение заработной платы не было передано при вызове функции, установить его равным 100000.

Название файла: show_employee.py"""