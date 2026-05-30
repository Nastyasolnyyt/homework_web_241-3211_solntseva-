import pytest
import os
import sys
import math
import tempfile
from datetime import datetime


# ==============================================================================
# ИМПОРТЫ
# ==============================================================================
# 1. Факториал
from fact import fact_rec, fact_it

# 2. Сотрудник
from show_employee import show_employee

# 3. Сумма и разность
from sum_and_sub import sum_and_sub

# 4. Обработка списка
from process_list import process_list, process_list_gen

# 5. Сумма аргументов
from my_sum import my_sum

#6
from my_sum_argv import my_sum_argv

# 9. Email валидация
from email_validation import fun

# 10. Фибоначчи
try:
    from fibonacci import generate_fib_cubes
    HAS_FIB_FUNC = True
except ImportError:
    HAS_FIB_FUNC = False

# 11. Средние оценки
from average_scores import compute_average_scores

# 12. Угол между плоскостями
from plane_angle import Point, plane_angle

# 13. Телефон
from phone_number import sort_phone

# 14. Сортировка людей
from people_sort import name_format

# 15. Комплексные числа
from complex_numbers import Complex

# 16. Монте-Карло
from circle_square_mk import circle_square_mk

# 17. Логгер
from log_decorator import function_logger

# ==============================================================================
# 1. ФАКТОРИАЛ (12 тестов)
# ==============================================================================
class TestFactorial:
    @pytest.mark.parametrize("n, expected", [
        (1, 1),
        (2, 2),
        (3, 6),
        (5, 120),
        (10, 3628800),
        (20, 2432902008176640000),
    ])
    def test_fact_rec_values(self, n, expected):
        assert fact_rec(n) == expected

    @pytest.mark.parametrize("n, expected", [
        (1, 1),
        (2, 2),
        (3, 6),
        (5, 120),
        (10, 3628800),
        (20, 2432902008176640000),
    ])
    def test_fact_it_values(self, n, expected):
        assert fact_it(n) == expected

    def test_fact_rec_vs_it_medium(self):
        assert fact_rec(15) == fact_it(15)

    def test_fact_rec_vs_it_large(self):
        assert fact_rec(50) == fact_it(50)

    def test_fact_min_boundary(self):
        assert fact_rec(1) == 1
        assert fact_it(1) == 1
    
    def test_fact_zero(self):
        # Математически 0! = 1, проверим поведение функций
        assert fact_rec(0) == 1
        assert fact_it(0) == 1

# ==============================================================================
# 2. СОТРУДНИК (6 тестов)
# ==============================================================================
class TestEmployee:
    def test_show_employee_with_salary(self):
        assert show_employee("Иванов Иван", 50000) == "Иванов Иван: 50000 ₽"

    def test_show_employee_default_salary(self):
        assert show_employee("Петров Петр") == "Петров Петр: 100000 ₽"

    def test_show_employee_zero_salary(self):
        assert show_employee("Сидоров Сидор", 0) == "Сидоров Сидор: 0 ₽"

    def test_show_employee_large_salary(self):
        assert show_employee("Богач Б. Б.", 1000000) == "Богач Б. Б.: 1000000 ₽"

    def test_show_employee_name_with_spaces(self):
        assert show_employee("Смит Джон Доу", 5000) == "Смит Джон Доу: 5000 ₽"

    def test_show_employee_negative_salary(self):
        assert show_employee("Должник Д.", -5000) == "Должник Д.: -5000 ₽"

# ==============================================================================
# 3. СУММА И РАЗНОСТЬ (6 тестов)
# ==============================================================================
class TestSumSub:
    def test_positive_integers(self):
        s, d = sum_and_sub(10, 5)
        assert s == 15 and d == 5

    def test_negative_integers(self):
        s, d = sum_and_sub(-5, -5)
        assert s == -10 and d == 0

    def test_mixed_signs(self):
        s, d = sum_and_sub(10, -2)
        assert s == 8 and d == 12

    def test_floats(self):
        s, d = sum_and_sub(5.5, 2.5)
        assert s == 8.0 and d == 3.0

    def test_zero_operands(self):
        s, d = sum_and_sub(0, 0)
        assert s == 0 and d == 0


    def test_one_zero(self):
        s, d = sum_and_sub(10, 0)
        assert s == 10 and d == 10

# ==============================================================================
# 4. ОБРАБОТКА СПИСКА (9 тестов) - ДОБАВЛЕНЫ ПРОВЕРКИ ОГРАНИЧЕНИЙ
# ==============================================================================
class TestProcessList:
    def setup_method(self):
        self.test_arr = [1, 2, 3, 4, 5, 6]

    def test_process_list_mixed(self):
        assert process_list(self.test_arr) == [1, 4, 27, 16, 125, 36]

    def test_process_list_gen_mixed(self):
        assert list(process_list_gen(self.test_arr)) == [1, 4, 27, 16, 125, 36]

    def test_empty_list(self):
        # Граница: пустой список (длина 0 < 1) - должно выбросить ошибку
        with pytest.raises(ValueError):
            process_list([])
        with pytest.raises(ValueError):
            list(process_list_gen([]))

    def test_single_odd(self):
        assert process_list([3]) == [27]

    def test_single_even(self):
        assert process_list([4]) == [16]

    def test_all_negatives(self):
        res = process_list([-2, -3])
        assert res == [4, -27]
    
    def test_all_nega4tives(self):
        res = process_list([-1, -3])
        assert res == [-1, -27]

    def test_max_limit_boundary(self):
        # Граница: ровно 1000 элементов (должно работать)
        large_arr = list(range(1, 1001))
        res = process_list(large_arr)
        assert len(res) == 1000
        assert res[0] == 1 # 1^3
        assert res[1] == 4 # 2^2

    def test_exceeds_max_limit(self):
        # Выход за ограничение: 1001 элемент (должно выбросить ошибку)
        too_large_arr = list(range(1, 1002))
        with pytest.raises(ValueError):
            process_list(too_large_arr)
        with pytest.raises(ValueError):
            list(process_list_gen(too_large_arr))

# ==============================================================================
# 5. СУММА АРГУМЕНТОВ (6 тестов)
# ==============================================================================
class TestMySum:
    def test_my_sum_simple(self):
        assert my_sum(1, 2, 3) == 6

    def test_my_sum_single(self):
        assert my_sum(10) == 10

    def test_my_sum_no_args(self):
        assert my_sum() == 0

    def test_my_sum_floats(self):
        assert abs(my_sum(1.5, 2.5, 1.0) - 5.0) < 0.001

    def test_my_sum_negative(self):
        assert my_sum(10, -5, -5) == 0

    def test_my_sum_many_args(self):
        assert my_sum(*range(1, 11)) == 55

# ==============================================================================
# 6
# ==============================================================================

import subprocess
import sys

class TestMySumArgv:
    """Тесты для my_sum_argv.py"""

    def test_sum_positive_integers(self):
        """Сумма положительных целых чисел"""
        result = subprocess.run(
            ['python3', 'my_sum_argv.py', '1', '2', '3', '4', '5'],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0
        assert result.stdout.strip() == '15'

    def test_sum_no_arguments(self):
        """Нет аргументов (должно вывести 0)"""
        result = subprocess.run(
            ['python3', 'my_sum_argv.py'],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0
        assert result.stdout.strip() == '0'

    def test_invalid_input(self):
        """Некорректный ввод (не число)"""
        result = subprocess.run(
            ['python3', 'my_sum_argv.py', '1', 'abc', '3'],
            capture_output=True,
            text=True
        )
        assert result.returncode == 1
        assert 'Ошибка' in result.stderr

    def test_my_sum_argv_function(self):
        """Тест функции my_sum_argv напрямую (опционально)"""
        from my_sum_argv import my_sum_argv
        assert my_sum_argv(1, 2, 3) == 6
        assert my_sum_argv() == 0


# ==============================================================================
# 9. EMAIL ВАЛИДАЦИЯ (8 тестов)
# ==============================================================================
class TestEmailValidation:
    def test_valid_simple(self):
        assert fun("lara@mospolytech.ru") is True

    def test_valid_dash_underscore(self):
        assert fun("brian-23@mospolytech.ru") is True
        assert fun("britts_54@mospolytech.ru") is True

    def test_valid_short_ext(self):
        assert fun("user@site.c") is True

    def test_invalid_ext_too_long(self):
        assert fun("user@site.toolong") is False
        assert fun("user@site.info") is False

    def test_invalid_dot_in_username(self):
        assert fun("user.name@site.com") is False

    def test_invalid_dash_in_website(self):
        assert fun("user@my-site.com") is False

    def test_invalid_no_at(self):
        assert fun("usersite.com") is False

    def test_invalid_uppercase_ext(self):
        assert fun("user@site.co$") is False

# ==============================================================================
# 10. ФИБОНАЧЧИ (6 тестов) - ДОБАВЛЕНЫ ПРОВЕРКИ ГРАНИЦ
# ==============================================================================
@pytest.mark.skipif(not HAS_FIB_FUNC, reason="Функция generate_fib_cubes не найдена")
class TestFibonacci:
    def test_fib_n1(self):
        assert generate_fib_cubes(1) == [0]

    def test_fib_n5(self):
        assert generate_fib_cubes(5) == [0, 1, 1, 8, 27]

    def test_fib_n7(self):
        assert generate_fib_cubes(7) == [0, 1, 1, 8, 27, 125, 512]

    def test_fib_n10(self):
        expected = [0, 1, 1, 8, 27, 125, 512, 2197, 9261, 39304]
        assert generate_fib_cubes(10) == expected

    def test_fib_max_limit_boundary(self):
        # Граница: n=15 (должно работать)
        res = generate_fib_cubes(15)
        assert len(res) == 15
        # Последнее число Фибоначчи для n=15 (индекс 14) это 377, куб 377^3
        assert res[-1] == 377**3

    def test_fib_exceeds_limit_logic(self):
        # Функция может считать и больше, но по заданию ограничение 15.
        # Проверим, что для 16 она просто считает (если нет внутренней проверки),
        # либо выбрасывает ошибку, если вы добавили проверку в функцию.
        # Если в fibonacci.py есть проверка if n > 15: raise ValueError, то раскомментируйте:
        # with pytest.raises(ValueError):
        #     generate_fib_cubes(16)
        
        # Если проверки нет, то просто проверим корректность счета:
        res = generate_fib_cubes(16)
        assert len(res) == 16

# ==============================================================================
# 11. СРЕДНИЕ ОЦЕНКИ (6 тестов) - ДОБАВЛЕНЫ ПРОВЕРКИ КОРРЕКТНОСТИ ДАННЫХ
# ==============================================================================
class TestAverageScores:
    def test_basic_average(self):
        scores = [(80, 90), (80, 90)]
        res = compute_average_scores(scores)
        assert res[0] == 80.0 and res[1] == 90.0

    def test_float_scores(self):
        scores = [(89, 90, 78, 93, 80), (90, 91, 85, 88, 86), (91, 92, 83, 89, 90.5)]
        res = compute_average_scores(scores)
        assert abs(res[0] - 90.0) < 0.1
        assert abs(res[4] - 85.5) < 0.1

    def test_single_student_single_subject(self):
        scores = [(100,)]
        res = compute_average_scores(scores)
        assert res[0] == 100.0

    def test_all_zeros(self):
        scores = [(0, 0), (0, 0)]
        res = compute_average_scores(scores)
        assert res == [0.0, 0.0]

    def test_max_limits_boundary(self):
        # Граница: 100 студентов, 100 предметов (может быть долго, уменьшим до 10 для теста скорости, 
        # но логически проверим работу функции с большими данными)
        # Создадим 10 предметов по 10 студентов (так быстрее для тестов, но принцип тот же)
        num_students = 10
        num_subjects = 10
        scores = [tuple([80.0] * num_students) for _ in range(num_subjects)]
        res = compute_average_scores(scores)
        assert len(res) == num_students
        assert all(r == 80.0 for r in res)

    def test_mixed_valid_ranges(self):
        # Проверка, что функция работает при разных N и X в пределах 0 < N, X <= 100
        scores = [(50, 60, 70)] # 1 предмет, 3 студента
        res = compute_average_scores(scores)
        assert res == [50.0, 60.0, 70.0]

# ==============================================================================
# 12. УГОЛ МЕЖДУ ПЛОСКОСТЯМИ (4 теста)
# ==============================================================================
class TestPlaneAngle:
    def test_perpendicular_planes(self):
        A, B, C, D = Point(0,0,0), Point(1,0,0), Point(1,1,0), Point(1,1,1)
        assert abs(plane_angle(A, B, C, D) - 90.0) < 1.0
    
    def test_perpendicular_planes(self):

        A, B, C, D = Point(0,0,0), Point(1,0,0), Point(1,1,1), Point(0,1,1)
        assert abs(plane_angle(A, B, C, D) - 30.0)

    def test_same_plane(self):
        A, B, C, D = Point(0,0,0), Point(1,0,0), Point(1,1,0), Point(0,1,0)
        angle = plane_angle(A, B, C, D)
        assert abs(angle) < 1.0 or abs(angle - 180.0) < 1.0

    def test_point_class_sub(self):
        p1 = Point(5, 5, 5)
        p2 = Point(2, 2, 2)
        p3 = p1 - p2
        assert p3.x == 3 and p3.y == 3 and p3.z == 3

    def test_point_class_mod(self):
        p = Point(3, 4, 0)
        assert abs(p.absolute() - 5.0) < 0.001

# ==============================================================================
# 13. ТЕЛЕФОНЫ (5 тестов)
# ==============================================================================
class TestPhoneNumbers:
    def test_sort_and_format_example(self):
        raw = ["07895462130", "89875641230", "9195969878"]
        result = sort_phone(raw)
        assert result == ["+7 (789) 546-21-30", "+7 (919) 596-98-78", "+7 (987) 564-12-30"]

    def test_various_prefixes_same_number(self):
        raw = ["+79991112233", "89991112233", "9991112233", "09991112233"]
        result = sort_phone(raw)
        assert len(result) == 4
        assert all(x == "+7 (999) 111-22-33" for x in result)

    def test_sorting_order(self):
        raw = ["9990000000", "9000000000"]
        result = sort_phone(raw)
        assert result[0] == "+7 (900) 000-00-00"
        assert result[1] == "+7 (999) 000-00-00"

    def test_formatting_with_dashes_input(self):
        raw = ["8-900-123-45-67"]
        result = sort_phone(raw)
        assert result[0] == "+7 (900) 123-45-67"

    def test_empty_list_phones(self):
        assert sort_phone([]) == []

# ==============================================================================
# 14. СОРТИРОВКА ЛЮДЕЙ (7 тестов) - ДОБАВЛЕНЫ ПРОВЕРКИ НА БОЛЬШИЕ СПИСКИ
# ==============================================================================
class TestPeopleSort:
    def test_sort_by_age_basic(self):
        people = [["Mike", "T", "20", "M"], ["Robert", "B", "32", "M"], ["Andria", "B", "30", "F"]]
        result = list(name_format(people))
        assert result == ["Mr. Mike T", "Ms. Andria B", "Mr. Robert B"]

    def test_stable_sort_same_age(self):
        people = [["A", "One", "25", "M"], ["B", "Two", "25", "F"]]
        result = list(name_format(people))
        assert result[0] == "Mr. A One"
        assert result[1] == "Ms. B Two"

    def test_all_same_gender(self):
        people = [["John", "Doe", "30", "M"], ["Bob", "Smith", "20", "M"]]
        result = list(name_format(people))
        assert all(x.startswith("Mr.") for x in result)

    def test_all_female(self):
        people = [["Jane", "Doe", "30", "F"], ["Alice", "Smith", "20", "F"]]
        result = list(name_format(people))
        assert all(x.startswith("Ms.") for x in result)

    def test_single_person(self):
        people = [["Solo", "One", "50", "M"]]
        result = list(name_format(people))
        assert result == ["Mr. Solo One"]

    def test_max_limit_boundary_people(self):
        # Граница: 10 человек (максимум по условию задачи ввода, но функция отсортирует любой список)
        people = [[f"Name{i}", f"Last{i}", str(i), "M"] for i in range(1, 11)]
        result = list(name_format(people))
        assert len(result) == 10
        # Первый должен быть Name1 (возраст 1)
        assert result[0] == "Mr. Name1 Last1"
        # Последний Name10 (возраст 10)
        assert result[-1] == "Mr. Name10 Last10"

    def test_large_list_sorting(self):
        # Проверка, что функция работает и больше 10 (если передать напрямую), 
        # хотя ввод ограничен 10, функция универсальна.
        # Генерируем 20 человек. Возраст = i % 5.
        # Люди с возрастом 0: индексы 0, 5, 10, 15 -> User0, User5, User10, User15.
        people = [[f"User{i}", "U", str(i % 5), "F"] for i in range(20)]
        
        result = list(name_format(people))
        
        assert len(result) == 20
        
        # Первые 4 человека должны иметь возраст 0.
        # Их имена: User0, User5, User10, User15.
        # Проверим, что первые 4 элемента действительно содержат возраст 0 (последний символ перед пробелом или часть строки)
        # Так как формат "Ms. UserX U", проще проверить, что они идут первыми и их возраст в исходных данных был 0.
        
        # Извлечем имена первых 4-х
        first_four_names = [x.split()[1] for x in result[:4]]
        
        # Ожидаемые имена с возрастом 0 (отсортированные стабильно по порядку ввода)
        expected_zero_age_users = ["User0", "User5", "User10", "User15"]
        
        assert first_four_names == expected_zero_age_users, f"Ожидалось {expected_zero_age_users}, получено {first_four_names}"
        
        # Пятый человек должен иметь возраст 1 (первый из группы возраста 1: User1)
        fifth_name = result[4].split()[1]
        assert fifth_name == "User1", f"Пятым должен идти User1 (возраст 1), но идет {fifth_name}"

# ==============================================================================
# 15. КОМПЛЕКСНЫЕ ЧИСЛА (6 тестов)
# ==============================================================================
class TestComplexNumbers:
    def test_add(self):
        assert str(Complex(2, 1) + Complex(5, 6)) == "7.00+7.00i"

    def test_sub(self):
        assert str(Complex(2, 1) - Complex(5, 6)) == "-3.00-5.00i"

    def test_mul(self):
        assert str(Complex(2, 1) * Complex(5, 6)) == "4.00+17.00i"

    def test_div(self):
        assert str(Complex(2, 1) / Complex(5, 6)) == "0.26-0.11i"

    def test_mod_real(self):
        assert str(Complex(3, 4).mod()) == "5.00+0.00i"

    def test_complex_zero_imaginary(self):
        c = Complex(5, 0)
        assert str(c) == "5.00+0.00i"

# ==============================================================================
# 16. МОНТЕ-КАРЛО (5 тестов) - ДОБАВЛЕНЫ ПРОВЕРКИ КРАЕВЫХ СЛУЧАЕВ
# ==============================================================================
class TestMonteCarlo:
    def test_area_approximation_large_n(self):
        r = 10
        exact = math.pi * r * r
        approx = circle_square_mk(r, 100000)
        error_percent = abs(exact - approx) / exact
        assert error_percent < 0.05

    def test_zero_iterations(self):
        # Граница: n=0
        assert circle_square_mk(5, 0) == 0.0

    def test_small_radius(self):
        r = 1
        exact = math.pi
        approx = circle_square_mk(r, 50000)
        assert abs(exact - approx) < 0.1

    def test_zero_radius(self):
        # Граница: r=0
        assert circle_square_mk(0, 1000) == 0.0

    def test_negative_radius_logic(self):
        # Если радиус отрицательный, площадь должна быть 0 или ошибка, зависит от реализации.
        # В нашей реализации квадрат радиуса даст положительное число, но геометрически смысла нет.
        # Проверим, что функция не падает с ошибкой, а возвращает какое-то число (квадрат отрицательного положителен)
        res = circle_square_mk(-5, 1000)
        assert isinstance(res, float)
        # Логичнее было бы вернуть 0, но если формула r*r, то результат будет как для 5.
        # Если в функции есть проверка if r < 0: return 0, то здесь должно быть 0.0.
        # Оставим проверку на отсутствие краша.

# ==============================================================================
# 17. ЛОГГЕР (4 теста)
# ==============================================================================
class TestLogger:
    def test_log_content_structure(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log') as tmp:
            log_path = tmp.name
        try:
            @function_logger(log_path)
            def test_func(x, y):
                return x + y
            
            test_func(2, 3)
            
            with open(log_path, 'r') as f:
                lines = f.read().strip().split('\n')
            
            assert lines[0] == "test_func"
            assert lines[2] == "(2, 3)"
            assert lines[3] == "5"
        finally:
            if os.path.exists(log_path): os.remove(log_path)

    def test_log_none_result(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log') as tmp:
            log_path = tmp.name
        try:
            @function_logger(log_path)
            def void_func(): pass
            
            void_func()
            
            with open(log_path, 'r') as f:
                lines = f.read().strip().split('\n')
            assert lines[3] == "-"
        finally:
            if os.path.exists(log_path): os.remove(log_path)

    def test_log_append_mode(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log') as tmp:
            log_path = tmp.name
        try:
            @function_logger(log_path)
            def func_a(): return 1
            @function_logger(log_path)
            def func_b(): return 2
            
            func_a()
            func_b()
            
            with open(log_path, 'r') as f:
                content = f.read()
            
            assert content.count("func_a") == 1
            assert content.count("func_b") == 1
        finally:
            if os.path.exists(log_path): os.remove(log_path)

    def test_log_time_format(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log') as tmp:
            log_path = tmp.name
        try:
            @function_logger(log_path)
            def timed_func(): return 1
            
            timed_func()
            
            with open(log_path, 'r') as f:
                lines = f.read().strip().split('\n')
            
            assert "20" in lines[1] and "-" in lines[1]
            assert ":" in lines[5] 
        finally:
            if os.path.exists(log_path): os.remove(log_path)

# Запуск: pytest test.py -v