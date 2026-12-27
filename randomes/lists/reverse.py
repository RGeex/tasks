"""
Задача
Дана последовательность строк, которую необходимо перевернуть таким образом,
чтобы их длина осталась такой же, как у исходных строк.

Пример:
Input:  {"I", "like", "big", "butts", "and", "I", "cannot", "lie!"}
Output: {"!", "eilt", "onn", "acIdn", "ast", "t", "ubgibe", "kilI"}
"""
import unittest
from typing import Any, Callable, List, Tuple


def reverse(a: List[str]) -> List[str]:
    """
    Переворачивает список с элементами сохраняя идентичность.
    """
    result = []
    tmp = "".join(a)[::-1]
    for s in a:
        result.append(tmp[:len(s)])
        tmp = tmp[len(s):]
    return result


def reverse_2(a: List[str]) -> List[str]:
    """
    Переворачивает список с элементами сохраняя идентичность.
    """
    tmp = reversed("".join(a))
    return ["".join(next(tmp) for _ in x) for x in a]


def reverse_3(a: List[str]) -> List[str]:
    """
    Переворачивает список с элементами сохраняя идентичность.
    """
    tmp = list("".join(a))
    return ["".join(tmp.pop() for _ in x) for x in a]


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(reverse, (
        (
            ["I", "like", "big", "butts", "and", "I", "cannot", "lie!"],
            ["!", "eilt", "onn", "acIdn", "ast", "t", "ubgibe", "kilI"],
        ),
        (
            ["?kn", "ipnr", "utotst", "ra", "tsn", "iksr", "uo", "yer", "ofebta", "eote", "vahu", "oyodpm", "ir", "hsyn", "amwoH"],
            ["How", "many", "shrimp", "do", "you", "have", "to", "eat", "before", "your", "skin", "starts", "to", "turn", "pink?"],
        )
    ))
    test(reverse_2, (
        (
            ["I", "like", "big", "butts", "and", "I", "cannot", "lie!"],
            ["!", "eilt", "onn", "acIdn", "ast", "t", "ubgibe", "kilI"],
        ),
        (
            ["?kn", "ipnr", "utotst", "ra", "tsn", "iksr", "uo", "yer", "ofebta", "eote", "vahu", "oyodpm", "ir", "hsyn", "amwoH"],
            ["How", "many", "shrimp", "do", "you", "have", "to", "eat", "before", "your", "skin", "starts", "to", "turn", "pink?"],
        )
    ))
    test(reverse_3, (
        (
            ["I", "like", "big", "butts", "and", "I", "cannot", "lie!"],
            ["!", "eilt", "onn", "acIdn", "ast", "t", "ubgibe", "kilI"],
        ),
        (
            ["?kn", "ipnr", "utotst", "ra", "tsn", "iksr", "uo", "yer", "ofebta", "eote", "vahu", "oyodpm", "ir", "hsyn", "amwoH"],
            ["How", "many", "shrimp", "do", "you", "have", "to", "eat", "before", "your", "skin", "starts", "to", "turn", "pink?"],
        )
    ))
