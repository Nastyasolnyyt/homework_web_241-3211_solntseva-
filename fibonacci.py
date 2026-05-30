import sys
sys.setrecursionlimit(200000)

cube = lambda x: x * x * x  # Лямбда-функция для возведения в куб

def fibonacci(n):
    """
    Генерирует список первых n чисел Фибоначчи, начиная с 0.
    """
    fib = []
    a, b = 0, 1
    for _ in range(n):
        fib.append(a)
        a, b = b, a + b
    return fib 

def generate_fib_cubes(n):
    """
    Вспомогательная функция для тестов: генерирует список кубов чисел Фибоначчи.
    """
    fib_list = fibonacci(n)
    return list(map(cube, fib_list))

if __name__ == '__main__':
    try:
        user_input = input("Введите целое число n (1 <= n <= 15): ")
        if not user_input.strip():
            raise ValueError("Пустой ввод")
            
        n = int(user_input)

        # ПРОВЕРКА НА ОГРАНИЧЕНИЕ 1 <= n <= 15
        if n < 1 or n > 15:
            print(f"Ошибка: Число n должно быть в диапазоне от 1 до 15. Вы ввели {n}.")
        else:
            # Основное требование задачи: использовать map и lambda
            result = list(map(cube, fibonacci(n)))
            print(result)
            
    except ValueError as e:
        print(f"Ошибка ввода: {e}. Пожалуйста, введите целое положительное число.")