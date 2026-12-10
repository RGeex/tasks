"""
Рассмотрим последовательность целых чисел xsи целевое целое число n. Ваша задача — написать функцию,
которая подсчитывает, сколько комбинаций индексов xsудовлетворяют двум правилам:

Размер комбинации должен быть на 1 меньше размераxs
Сумма элементов, соответствующих индексам, должна равнятьсяn
Например:

xs = [5, 0, 0, 2], n = 7

All combinations of indexes (of size 3)
{0, 1, 2} -> 5 + 0 + 0 = 5
{0, 1, 3} -> 5 + 0 + 2 = 7
{0, 2, 3} -> 5 + 0 + 2 = 7
{1, 2, 3} -> 0 + 0 + 2 = 2

Only 2 combinations match the target -> Answer = 2
"""
import unittest
from typing import Any, Callable, List, Tuple
from itertools import combinations


def num_combo(xs: List, n: int) -> int:
    """
    Определяет кол-во комбинаций удовлетворяющих условиям.
    """
    return sum(sum(x) == n for x in combinations(xs, len(xs) - 1))


def num_combo_2(xs: List, n: int) -> int:
    """
    Определяет кол-во комбинаций удовлетворяющих условиям.
    """
    return xs.count(sum(xs)-n)


def num_combo_3(xs: List, n: int) -> int:
    """
    Определяет кол-во комбинаций удовлетворяющих условиям.
    """
    count = 0
    total_sum_xs = sum(xs)

    for i in range(len(xs)):

        current_combination_sum = total_sum_xs - xs[i]

        if current_combination_sum == n:
            count += 1

    return count


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(*key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(num_combo, (
        (([2, 0, 0, 0, 1], 1), 1),
        (([2, 0, 0, 0, 1], 3), 3),
        (([0, 0, 0, 0, 0], 0), 5),
        (([0, 0, 0, 0, 1], 1), 4),
        (([0, 0, 0, 0, 1], 2), 0),
    ))
    test(num_combo_2, (
        (([2, 0, 0, 0, 1], 1), 1),
        (([2, 0, 0, 0, 1], 3), 3),
        (([0, 0, 0, 0, 0], 0), 5),
        (([0, 0, 0, 0, 1], 1), 4),
        (([0, 0, 0, 0, 1], 2), 0),
    ))
    test(num_combo_3, (
        (([2, 0, 0, 0, 1], 1), 1),
        (([2, 0, 0, 0, 1], 3), 3),
        (([0, 0, 0, 0, 0], 0), 5),
        (([0, 0, 0, 0, 1], 1), 4),
        (([0, 0, 0, 0, 1], 2), 0),
    ))
