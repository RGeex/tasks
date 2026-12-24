"""
Вам нужно найти все числа от 1 включительно до заданного числа x, содержащие заданную цифру d.
Значение d всегда будет от 0 до 9.
Значение x всегда будет больше 0.

Возвращать нужно в виде массива.

количество этих чисел,
их сумма
и их продукцию.

Например:
x = 11
d = 1
->
Numbers: 1, 10, 11
Return: [3, 22, 110]

Если нет чисел, включая эту цифру, верните [0,0,0].
"""
import unittest
from typing import Any, Callable, List, Tuple
from functools import reduce
from operator import mul
from math import prod


def numbers_with_digit_inside(x: int, d: int) -> List[int]:
    """
    Поиск заданных чисел и подсчет статистических данных.
    """
    arr = [n for n in range(1, x + 1) if str(d) in str(n)]
    return [len(arr), sum(arr), reduce(mul, arr or [0])]


def numbers_with_digit_inside_2(x: int, d: int) -> List[int]:
    """
    Поиск заданных чисел и подсчет статистических данных.
    """
    arr = [n for n in range(1, x + 1) if str(d) in str(n)]
    return [len(arr), sum(arr), prod(arr or [0])]


def numbers_with_digit_inside_3(x: int, d: int) -> List[int]:
    """
    Поиск заданных чисел и подсчет статистических данных.
    """
    arr = [n for n in range(1, x + 1) if str(d) in str(n)]
    return [len(arr), sum(arr), reduce(lambda a, b: a * b, arr or [0])]


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(*key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(numbers_with_digit_inside, (
        ((5, 6), [0, 0, 0]),
        ((1, 0), [0, 0, 0]),
        ((7, 6), [1, 6, 6]),
        ((11, 1), [3, 22, 110]),
        ((20, 0), [2, 30, 200]),
        ((44, 4), [9, 286, 5955146588160]),
    ))
    test(numbers_with_digit_inside_2, (
        ((5, 6), [0, 0, 0]),
        ((1, 0), [0, 0, 0]),
        ((7, 6), [1, 6, 6]),
        ((11, 1), [3, 22, 110]),
        ((20, 0), [2, 30, 200]),
        ((44, 4), [9, 286, 5955146588160]),
    ))
    test(numbers_with_digit_inside_3, (
        ((5, 6), [0, 0, 0]),
        ((1, 0), [0, 0, 0]),
        ((7, 6), [1, 6, 6]),
        ((11, 1), [3, 22, 110]),
        ((20, 0), [2, 30, 200]),
        ((44, 4), [9, 286, 5955146588160]),
    ))
