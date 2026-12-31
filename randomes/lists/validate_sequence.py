"""
Создайте функцию, которая будет возвращать true, если все числа в последовательности следуют
одному и тому же шаблону счета. Если последовательность чисел не следует одному и тому же
шаблону, функция должна возвращать false.

Последовательности будут представлены в виде массивов различной длины. Каждый массив будет
содержать как минимум 3 числа.

Все последовательности простые и не будут увеличиваться с изменяющимся шагом, как, например,
последовательность Фибоначчи.

Примеры:

     [1,2,3,4,5,6,7,8,9] --> true
     [1,2,3,4,5,8,7,8,9] --> false
            [2,4,6,8,10] --> true
             [0,2,4,6,8] --> true
             [1,3,5,7,9] --> true
      [1,2,4,8,16,32,64] --> false
[0,1,1,2,3,5,8,13,21,34] --> false
"""
import unittest
from typing import Any, Callable, List, Tuple


def validate_sequence(sequence: List[int]) -> bool:
    """
    Определяет, следует ли последовательность одному и тому же шаблону счета.
    """
    return len({a - b for a, b in zip(sequence, sequence[1:])}) == 1


def validate_sequence_2(sequence: List[int]) -> bool:
    """
    Определяет, следует ли последовательность одному и тому же шаблону счета.
    """
    return sequence == list(range(sequence[0], sequence[-1] + 1, sequence[1] - sequence[0]))


def validate_sequence_3(sequence: List[int]) -> bool:
    """
    Определяет, следует ли последовательность одному и тому же шаблону счета.
    """
    return sum(sequence) == (sequence[0] + sequence[-1]) * len(sequence) / 2


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(validate_sequence, (
        ([1, 2, 3, 4, 5, 8, 7, 8, 9], False),
        ([2, 8, 6, 7, 4, 3, 1, 5, 9], False),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], True),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8], True),
        ([1, 3, 5, 7, 9, 11, 13, 15], True),
        ([1, 3, 5, 7, 8, 12, 14, 16], False),
        ([0, 1, 1, 2, 3, 5, 8, 13, 21, 34], False),
    ))
    test(validate_sequence_2, (
        ([1, 2, 3, 4, 5, 8, 7, 8, 9], False),
        ([2, 8, 6, 7, 4, 3, 1, 5, 9], False),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], True),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8], True),
        ([1, 3, 5, 7, 9, 11, 13, 15], True),
        ([1, 3, 5, 7, 8, 12, 14, 16], False),
        ([0, 1, 1, 2, 3, 5, 8, 13, 21, 34], False),
    ))
    test(validate_sequence_3, (
        ([1, 2, 3, 4, 5, 8, 7, 8, 9], False),
        ([2, 8, 6, 7, 4, 3, 1, 5, 9], False),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], True),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8], True),
        ([1, 3, 5, 7, 9, 11, 13, 15], True),
        ([1, 3, 5, 7, 8, 12, 14, 16], False),
        ([0, 1, 1, 2, 3, 5, 8, 13, 21, 34], False),
    ))
