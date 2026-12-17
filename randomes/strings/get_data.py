"""
В этом задании ваша задача — создать класс Dictionary,
в который вы сможете добавлять слова и их словарные статьи.

Пример:

>>> d = Dictionary()

>>> d.newentry('Apple', 'A fruit that grows on trees')

>>> print(d.look('Apple'))
A fruit that grows on trees

>>> print(d.look('Banana'))
Can't find entry for Banana
"""
import unittest
from typing import Any, Callable, Tuple


class Dictionary():
    """
    Словарь для хранения данных.
    """
    _data = {}

    def newentry(self, word: str, definition: str) -> None:
        self._data[word] = definition

    def look(self, key: str) -> str:
        return self._data.get(key, f"Can't find entry for {key}")


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    d = Dictionary()
    d.newentry("Apple", "A fruit")
    d.newentry("Soccer", "A sport")
    d.newentry("soccer", "a sport")
    test(d.look, (
        ("Apple", "A fruit"),
        ("Soccer", "A sport"),
        ("Hi", "Can't find entry for Hi"),
        ("Ball", "Can't find entry for Ball"),
        ("soccer", "a sport"),
    ))
