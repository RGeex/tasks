"""
Введение
Цифровой шифр присваивает каждой букве алфавита уникальный номер. Например:

 a  b  c  d  e  f  g  h  i  j  k  l  m
 1  2  3  4  5  6  7  8  9 10 11 12 13
 n  o  p  q  r  s  t  u  v  w  x  y  z
14 15 16 17 18 19 20 21 22 23 24 25 26
Вместо букв в зашифрованном слове мы пишем соответствующее число, например, слово «скаут»:

 s  c  o  u  t
19  3 15 21 20
Затем к каждой полученной цифре добавляются последовательные цифры из ключа.
Например, в случае ключа, равного 1939:

   s  c  o  u  t
  19  3 15 21 20
 + 1  9  3  9  1
 ---------------
  20 12 18 30 21
  
   m  a  s  t  e  r  p  i  e  c  e
  13  1 19 20  5 18 16  9  5  3  5
+  1  9  3  9  1  9  3  9  1  9  3
  --------------------------------
  14 10 22 29  6 27 19 18  6  12 8
Задача
Напишите функцию, которая принимает strстроку и keyчисло и возвращает массив целых чисел,
представляющих закодированное значение str.

Ввод/Вывод
Входная strстрока состоит только из строчных букв.
Входное keyчисло — положительное целое число.

Пример
Encode("scout",1939);  ==>  [ 20, 12, 18, 30, 21]
Encode("masterpiece",1939);  ==>  [ 14, 10, 22, 29, 6, 27, 19, 18, 6, 12, 8]
"""
import unittest
from typing import Any, Callable, List, Tuple
from itertools import cycle
from string import ascii_lowercase as abc


def encode(message: str, key: int) -> List[int]:
    """
    Зашифровывает сообщение.
    """
    keys = list(map(int, str(key)))
    return [ord(x) - 96 + keys[i % len(keys)] for i, x in enumerate(message)]


def encode_2(message: str, key: int) -> List[int]:
    """
    Зашифровывает сообщение.
    """
    return [ord(a) - 96 + int(b) for a,b in zip(message,cycle(str(key)))]


def encode_3(message: str, key: int) -> List[int]:
    """
    Зашифровывает сообщение.
    """
    return [ ord(char) - 96 + int(str(key)[i % len(str(key))]) for i, char in enumerate(message) ]


def encode_4(message: str, key: int) -> List[int]:
    """
    Зашифровывает сообщение.
    """
    return [("_" + abc).index(a) + int(b) for a, b in zip(message, cycle(str(key)))]


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(*key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(encode, (
        (("scout", 1939), [20, 12, 18, 30, 21]),
        (("masterpiece", 1939), [14, 10, 22, 29, 6, 27, 19, 18, 6, 12, 8]),
    ))
    test(encode_2, (
        (("scout", 1939), [20, 12, 18, 30, 21]),
        (("masterpiece", 1939), [14, 10, 22, 29, 6, 27, 19, 18, 6, 12, 8]),
    ))
    test(encode_3, (
        (("scout", 1939), [20, 12, 18, 30, 21]),
        (("masterpiece", 1939), [14, 10, 22, 29, 6, 27, 19, 18, 6, 12, 8]),
    ))
    test(encode_4, (
        (("scout", 1939), [20, 12, 18, 30, 21]),
        (("masterpiece", 1939), [14, 10, 22, 29, 6, 27, 19, 18, 6, 12, 8]),
    ))
