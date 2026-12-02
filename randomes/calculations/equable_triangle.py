"""
Треугольник называется равноугловым, если его площадь равна его периметру.
Верните значение true, если это равноугловой треугольник, иначе верните значение
false. Вам будет предоставлена ​​длина сторон треугольника. Удачного программирования!
"""
import unittest
from typing import Any, Callable, Tuple


def equable_triangle(a: int, b: int, c: int) -> bool:
    """
    Проверяет, является литреугольник равноугловым.
    """
    return (a + b + c) * 16 == (a + b - c) * (b + c - a) * (c + a - b)


def equable_triangle_2(a: int, b: int, c: int) -> bool:
    """
    Проверяет, является литреугольник равноугловым.
    """
    p = a + b + c
    ph = p / 2
    return p * p == ph * (ph - a) * (ph - b) * (ph - c)


def equable_triangle_3(a: int, b: int, c: int) -> bool:
    """
    Проверяет, является литреугольник равноугловым.
    """
    p = (a + b + c) / 2
    return (p * (p - a) * (p - b) * (p - c)) ** .5 == 2 * p


def equable_triangle_4(a: int, b: int, c: int) -> bool:
    """
    Проверяет, является литреугольник равноугловым.
    """
    s = (a + b + c) / 2
    return a + b + c == (s*(s-a)*(s-b)*(s-c)) ** 0.5


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(*key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(equable_triangle, (
        ((5, 12, 13), True),
        ((2, 3, 4), False),
        ((6, 8, 10), True),
        ((7, 15, 20), True),
        ((17, 17, 30), False),
        ((7, 10, 12), False),
        ((6, 11, 12), False),
        ((25, 25, 45), False),
        ((13, 37, 30), False),
        ((6, 25, 29), True),
        ((10, 11, 18), False),
        ((73, 9, 80), False),
        ((12, 35, 37), False),
        ((120, 109, 13), False),
        ((9, 10, 17), True),
    ))
    test(equable_triangle_2, (
        ((5, 12, 13), True),
        ((2, 3, 4), False),
        ((6, 8, 10), True),
        ((7, 15, 20), True),
        ((17, 17, 30), False),
        ((7, 10, 12), False),
        ((6, 11, 12), False),
        ((25, 25, 45), False),
        ((13, 37, 30), False),
        ((6, 25, 29), True),
        ((10, 11, 18), False),
        ((73, 9, 80), False),
        ((12, 35, 37), False),
        ((120, 109, 13), False),
        ((9, 10, 17), True),
    ))
    test(equable_triangle_3, (
        ((5, 12, 13), True),
        ((2, 3, 4), False),
        ((6, 8, 10), True),
        ((7, 15, 20), True),
        ((17, 17, 30), False),
        ((7, 10, 12), False),
        ((6, 11, 12), False),
        ((25, 25, 45), False),
        ((13, 37, 30), False),
        ((6, 25, 29), True),
        ((10, 11, 18), False),
        ((73, 9, 80), False),
        ((12, 35, 37), False),
        ((120, 109, 13), False),
        ((9, 10, 17), True),
    ))
    test(equable_triangle_4, (
        ((5, 12, 13), True),
        ((2, 3, 4), False),
        ((6, 8, 10), True),
        ((7, 15, 20), True),
        ((17, 17, 30), False),
        ((7, 10, 12), False),
        ((6, 11, 12), False),
        ((25, 25, 45), False),
        ((13, 37, 30), False),
        ((6, 25, 29), True),
        ((10, 11, 18), False),
        ((73, 9, 80), False),
        ((12, 35, 37), False),
        ((120, 109, 13), False),
        ((9, 10, 17), True),
    ))
