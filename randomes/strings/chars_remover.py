"""
В этом задании вам будет дана строка в нижнем регистре, и ваша задача будет заключаться в удалении k
символы из этой строки, используя следующее правило:

— Сначала удалите все буквы «а», затем буквы «б», потом «с» и так далее...
- Сначала удалите самый левый символ.

For example:
solve('abracadabra', 1) = 'bracadabra' # remove the leftmost 'a'.
solve('abracadabra', 2) = 'brcadabra'  # remove 2 'a' from the left.
solve('abracadabra', 6) = 'rcdbr'      # remove 5 'a', remove 1 'b'
solve('abracadabra', 8) = 'rdr'
solve('abracadabra',50) = ''
"""
import unittest
from typing import Any, Callable, Tuple


def chars_remover(st: str, k: int) -> str:
    """
    Удаляет символы из строки по заданным правилам.
    """
    while st and k:
        st, k = st.replace(a := min(st), "", k), k - min(k, st.count(a))
    return st


def chars_remover_2(st: str, k: int) -> str:
    """
    Удаляет символы из строки по заданным правилам.
    """
    for l in sorted(st)[:k]:
        st = st.replace(l, '', 1)
    return st


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(*key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(chars_remover, (
        (('abracadabra', 1), 'bracadabra'),
        (('abracadabra', 2), 'brcadabra'),
        (('abracadabra', 6), 'rcdbr'),
        (('abracadabra', 8), 'rdr'),
        (('abracadabra', 50), ''),
        (('hxehmvkybeklnj', 5), 'xmvkyklnj'),
        (('cccaabababaccbc', 3), 'cccbbabaccbc'),
        (('cccaabababaccbc', 9), 'cccccc'),
        (('u', 1), ''),
        (('back', 3), 'k'),
    ))
    test(chars_remover_2, (
        (('abracadabra', 1), 'bracadabra'),
        (('abracadabra', 2), 'brcadabra'),
        (('abracadabra', 6), 'rcdbr'),
        (('abracadabra', 8), 'rdr'),
        (('abracadabra', 50), ''),
        (('hxehmvkybeklnj', 5), 'xmvkyklnj'),
        (('cccaabababaccbc', 3), 'cccbbabaccbc'),
        (('cccaabababaccbc', 9), 'cccccc'),
        (('u', 1), ''),
        (('back', 3), 'k'),
    ))
