"""
Между каждыми двумя синими бусинами расположены две красные бусины.
Всего N синих бусин. Рассмотрев приведенное ниже расположение,
определите количество красных бусин.

@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @

Реализуйте функцию, возвращающую количество красных бусин.
Если синих бусин меньше двух, верните 0.
"""
import unittest
from typing import Any, Callable, Tuple


def count_red_beads(n: int) -> int:
    """
    Определяет кол-во красных бусин.
    """
    return max(0, 2 * (n - 1))


def count_red_beads_2(n: int) -> int:
    """
    Определяет кол-во красных бусин.
    """
    return (n - 1) * 2 if n >= 2 else 0


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(count_red_beads, (
        (1, 0),
        (3, 4),
        (5, 8),
    ))
    test(count_red_beads_2, (
        (1, 0),
        (3, 4),
        (5, 8),
    ))
