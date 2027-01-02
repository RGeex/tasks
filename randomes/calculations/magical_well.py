"""
Задача
Вы стоите у волшебного колодца. На нём написаны два положительных целых числа: a и b.
Каждый раз, когда вы бросаете волшебный шарик в колодец, он даёт вам a * b доллары,
а затем и a, и b увеличиваются на 1. У вас есть nволшебные шарики. Сколько денег вы заработаете?

Пример
При a = 1, b = 2 и n = 2 выходной сигнал должен быть следующим:8

Вы бросите первый шарик и получите 2 доллара, после чего числа станут 2 и 3.
Когда вы бросите второй шарик, колодец даст вам 6 долларов.
В общей сложности вы заработаете 8 долларов. Таким образом, результат равен 8.

Ввод/вывод
[input]целое числоa

Ограничения:1 ≤ a ≤ 2000

[input]целое числоb

Ограничения:1 ≤ b ≤ 2000

[input]целое числоn

Количество имеющихся у вас волшебных шариков, неотрицательное целое число.

Ограничения:0 ≤ n ≤ 5

[output]целое число
"""
import unittest
from typing import Any, Callable, Tuple


def magical_well(a: int, b: int, n: int) -> int:
    """
    Определяет кол-во денег, которые можно заработать.
    """
    return sum((a + i) * (b + i) for i in range(n))


def magical_well_2(a: int, b: int, n: int) -> int:
    """
    Определяет кол-во денег, которые можно заработать.
    """
    return (3 * a * (2 * b + n - 1) + (n - 1) * (3 * b + 2 * n - 1)) * n // 6


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(*key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(magical_well, (
        ((1, 2, 2), 8),
        ((1, 1, 1), 1),
        ((6, 5, 3), 128),
    ))
    test(magical_well_2, (
        ((1, 2, 2), 8),
        ((1, 1, 1), 1),
        ((6, 5, 3), 128),
    ))
