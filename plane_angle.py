import math

class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
        
    def __sub__(self, no):
        """Вычитание двух точек (векторов). Возвращает новый вектор."""
        return Point(self.x - no.x, self.y - no.y, self.z - no.z)        
       
    def dot(self, no):
        """Скалярное произведение двух векторов."""
        return self.x * no.x + self.y * no.y + self.z * no.z        
        
    def cross(self, no):
        """Векторное произведение двух векторов."""
        # Формула векторного произведения:
        # x = y1*z2 - z1*y2
        # y = z1*x2 - x1*z2
        # z = x1*y2 - y1*x2
        x = self.y * no.z - self.z * no.y
        y = self.z * no.x - self.x * no.z
        z = self.x * no.y - self.y * no.x
        return Point(x, y, z)        
        
    def absolute(self):
        """Длина вектора (модуль)."""
        return math.sqrt(self.x ** 2 + self.y ** 2 + self.z ** 2)

def plane_angle(a, b, c, d):
    # Вычисляем векторы AB, BC, CD
    # По условию: AB = B - A, BC = C - B (в условии опечатка "BC=B-C", обычно вектор BC = C - B, 
    # но давайте проверим логику. Вектор из точки B в точку C это координаты конца минус начала: C - B.
    # Если в задании явно написано BC = B - C, то это вектор CB. 
    # Однако формула угла между плоскостями работает независимо от направления нормалей, 
    # так как мы берем модуль косинуса или просто угол между нормалями. 
    # Стандартное определение вектора BC = C - B. Будем использовать стандартное.
    
    ab = b - a
    bc = c - b
    cd = d - c
    
    # Вычисляем нормали к плоскостям через векторное произведение
    # X = AB x BC
    x = ab.cross(bc)
    
    # Y = BC x CD
    y = bc.cross(cd)
    
    # Скалярное произведение нормалей (X, Y)
    dot_product = x.dot(y)
    
    # Длины нормалей |X| и |Y|
    abs_x = x.absolute()
    abs_y = y.absolute()
    
    # Вычисляем косинус угла: cos(phi) = (X, Y) / (|X| * |Y|)
    # Защита от деления на ноль (если векторы коллинеарны и длина нормали 0)
    if abs_x == 0 or abs_y == 0:
        return 0.0
        
    cos_phi = dot_product / (abs_x * abs_y)
    
    # Ограничиваем значение косинуса диапазоном [-1, 1] для избежания ошибок округления в acos
    cos_phi = max(-1.0, min(1.0, cos_phi))
    
    # Находим угол в радианах
    phi_radians = math.acos(cos_phi)
    
    # Переводим в градусы
    phi_degrees = math.degrees(phi_radians)
    
    return phi_degrees

if __name__ == '__main__':
    # Пример использования и тестирования
    # Ввод координат 4 точек: x y z
    try:
        points = []
        for _ in range(4):
            coords = list(map(float, input().split()))
            points.append(Point(coords[0], coords[1], coords[2]))
            
        result = plane_angle(points[0], points[1], points[2], points[3])
        print(f"{result:.2f}")
    except (ValueError, EOFError, IndexError):
        print("Ошибка ввода. Ожидалось 4 строки по 3 числа.")