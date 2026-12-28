"""
Задача
Вам дан список чисел, и ваша задача — вернуть список, в котором каждая пара нечетных элементов перевернута.

Пример
[15,6,3,19,4,2,103]становится[6,15,3,19,2,4,103]

В этом примере пары [15,6]и [4,2]поменяны местами, поскольку это пары 1и 3.

Примечания
Вам будут предоставлены только списки с номерами.
"""
import unittest
from typing import Any, Callable, List, Tuple


def flip_pairs(nums: List[int]) -> List[int]:
    """
    Переворачивает пары нечетных элементов.
    """
    for i in range(1, len(nums), 4):
        nums[i-1], nums[i] = nums[i], nums[i-1]
    return nums


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(flip_pairs, (
        ([15, 6, 3, 19, 4, 2, 103], [6, 15, 3, 19, 2, 4, 103]),
        ([1, 2, 3, 4], [2, 1, 3, 4]),
        ([1, 2, 3, 4, 5, 6, 7, 8], [2, 1, 3, 4, 6, 5, 7, 8]),
    ))
