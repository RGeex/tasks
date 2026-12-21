"""

Задача
Мальчик идёт долгий путь из школы домой. Чтобы сделать прогулку интереснее,
он решает сложить номера всех домов, мимо которых проходит. К сожалению,
не на всех домах есть номера, и, кроме того, мальчик регулярно меняет улицы,
поэтому номера отображаются не в определённом порядке.

В какой-то момент во время прогулки мальчик натыкается на дом с 0написанным на нем номером,
что так его удивляет, что он прекращает складывать числа в свой счет сразу после того,
как видит этот дом.

Для данной последовательности домов определите сумму, которую получит мальчик. Гарантируется,
что на пути всегда будет хотя бы один дом со значением 0.

Пример
В этом случае inputArray = [5, 1, 2, 3, 0, 1, 5, 0, 2]на выходе должно быть 11.

Ответ был получен в виде 5 + 1 + 2 + 3 = 11.
"""
import unittest
from typing import Any, Callable, List, Tuple
from itertools import takewhile


def house_numbers_sum(inp: List[int]) -> int:
    """
    Подсчет номеров домов до первого 0-го.
    """
    res = 0
    for n in inp:
        if n == 0:
            break
        res += n
    return res


def house_numbers_sum_2(inp: List[int]) -> int:
    """
    Подсчет номеров домов до первого 0-го.
    """
    return sum(inp[:inp.index(0)])


def house_numbers_sum_3(inp: List[int]) -> int:
    """
    Подсчет номеров домов до первого 0-го.
    """
    return sum(takewhile(bool, inp))


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(house_numbers_sum, (
        ([5, 1, 2, 3, 0, 1, 5, 0, 2], 11),
        ([4, 2, 1, 6, 0], 13),
        ([4, 1, 2, 3, 0, 10, 2], 10),
        ([0, 1, 2, 3, 4, 5], 0),
    ))
    test(house_numbers_sum_2, (
        ([5, 1, 2, 3, 0, 1, 5, 0, 2], 11),
        ([4, 2, 1, 6, 0], 13),
        ([4, 1, 2, 3, 0, 10, 2], 10),
        ([0, 1, 2, 3, 4, 5], 0),
    ))
    test(house_numbers_sum_3, (
        ([5, 1, 2, 3, 0, 1, 5, 0, 2], 11),
        ([4, 2, 1, 6, 0], 13),
        ([4, 1, 2, 3, 0, 10, 2], 10),
        ([0, 1, 2, 3, 4, 5], 0),
    ))
