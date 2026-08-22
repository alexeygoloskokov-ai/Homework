# Задание 1
# Написать функцию, принимающую некоторую информацию о геометрической фигуре
# и рассчитывающую площадь данной фигуры.
# - Ромб с диагоналями d1 и d2 (s = (d1*d2) / 2)
# - Квадрат со стороной a (s = a^2)
# - Трапеция с основаниями a, b и высотой h (s = 1/2 * (a+b) * h)
# - Круг с радиусом r (s = Pi * r^2)

import math


def calculate_area(figure_type, **kwargs):
    if figure_type == 'rhombus':
        d1 = kwargs.get('d1')
        d2 = kwargs.get('d2')
        if d1 is None or d2 is None:
            return 'invalid data'
        return (d1 * d2) / 2

    elif figure_type == 'square':
        a = kwargs.get('a')
        if a is None:
            return 'invalid data'
        return a ** 2

    elif figure_type == 'trapezoid':
        a = kwargs.get('a')
        b = kwargs.get('b')
        h = kwargs.get('h')
        if a is None or b is None or h is None:
            return 'invalid data'
        return 0.5 * (a + b) * h

    elif figure_type == 'circle':
        r = kwargs.get('r')
        if r is None:
            return 'invalid data'
        return math.pi * r ** 2

    else:
        return 'invalid data'


print(calculate_area('rhombus', d1=10, d2=8))
print(calculate_area('square', a=5))
print(calculate_area('trapezoid', a=12, b=3, h=6))
print(calculate_area('circle', r=18))
print(calculate_area('unknown', a=1, b=2, c=3))
