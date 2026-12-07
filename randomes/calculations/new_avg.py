"""
Бухгалтерскую отчетность ассоциации «От лишнего веса к стройности» (Fat to Fit Club, FFC) ведет
Джон в качестве бухгалтера-волонтера. Ассоциация финансируется за счет финансовых пожертвований
щедрых благотворителей. У Джона есть список. первый nпожертвования: [14, 30, 5, 7, 9, 11, 15]
Он хочет знать, сколько следующий благодетель должен пожертвовать ассоциации, чтобы... среднее
значение первого n + 1Пожертвования должны достичь в среднем 30. После произведенных вычислений
он обнаружил 149Он считает, что мог совершить ошибку.

Вы могли бы ему помочь?

Задача
Функция должна возвращать ожидаемую сумму пожертвования. (округленное до ближайшего целого числа),
что позволит достичь среднего значения.

Если последнее пожертвование окажется неположительным числом (<= 0)Джон хочет, чтобы мы либо выдали
ошибку, либо вернули такое значение, чтобы он ясно увидел, что его ожидания недостаточно высоки.

В разделе "Примеры тестов" вы можете увидеть, что нужно вернуть.

Примечания:
Все пожертвования и новое среднее значение представляют собой числа (целые или с плавающей запятой),
массив пожертвований может быть пустым.
См. примеры ниже и раздел «Примеры тестов», чтобы узнать, какой тип возврата следует выполнить.
array: [14, 30, 5, 7, 9, 11, 15], new average: 92 -> result: 645
array: [14, 30, 5, 7, 9, 11, 15], new average: 2  -> result: variable, see "Sample Tests" 
"""
import unittest
from typing import Any, Callable, List, Tuple
from math import ceil


def new_avg(arr: List[int], newavg: int) -> int:
    """
    Возвращает ожидаемую сумму пожертвования.
    """
    required = ceil(newavg * (len(arr) + 1) - sum(arr))
    assert required > 0
    return required


def new_avg_2(arr: List[int], newavg: int) -> int:
    """
    Возвращает ожидаемую сумму пожертвования.
    """
    result =  ceil(newavg*(len(arr)+1)-sum(arr))    
    if result <= 0:
        raise ValueError('error')
    else:
        return result


def new_avg_3(arr: List[int], newavg: int) -> int:
    """
    Возвращает ожидаемую сумму пожертвования.
    """
    nums_sum = total_nums = 0
    for a in arr:
        nums_sum += a
        total_nums += 1
    donation = ceil((newavg * (total_nums + 1)) - nums_sum)
    if donation > 0:
        return donation
    raise ValueError


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(*key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(new_avg, (
        (([14, 30, 5, 7, 9, 11, 16], 90), 628),
        (([14, 30, 5, 7, 9, 11, 15], 92), 645),
    ))
    test(new_avg_2, (
        (([14, 30, 5, 7, 9, 11, 16], 90), 628),
        (([14, 30, 5, 7, 9, 11, 15], 92), 645),
    ))
    test(new_avg_3, (
        (([14, 30, 5, 7, 9, 11, 16], 90), 628),
        (([14, 30, 5, 7, 9, 11, 15], 92), 645),
    ))
