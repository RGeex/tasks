"""
Поздно вечером в доме Таннеров АЛЬФ ремонтировал свой космический корабль,
чтобы вернуться в Мелмак. К несчастью для него, он забыл включить стояночный тормоз,
и корабль взлетел во время ремонта. Теперь он завис в космосе.

У ALF есть технология, позволяющая вернуть космический корабль на Землю,
если ему удастся определить его местоположение.

Вы можете помочь ALF?

Дана карта:

..........
..........
..........
.......X..
..........
..........
Карта будет представлена ​​в виде строки с разделительными линиями. В левом нижнем углу \n
карты находится космический корабль ALF.[0, 0]X

В этом примере космический корабль находится в координатах [7, 2].

Если вы обнаружите космический корабль, верните массив из 2 целых чисел
[x, y](JavaScript, CoffeeScript, Ruby) / отформатированной строки "[x, y]"(C++, Java).

Если вы не сможете найти космический корабль, вернитесь."Spaceship lost forever."

Карта может быть не квадратной, но она всегда будет прямоугольной.
В начале и конце карты не будет никаких новых строк.
"""
import unittest
from typing import Any, Callable, List, Tuple


def find_spaceship(astromap: str) -> str | List[int]:
    """
    Поиск координат корабля.
    """
    return next(([x.rfind("X"), i] for i, x in enumerate(astromap.split("\n")[::-1]) if "X" in x), "Spaceship lost forever.")


def test(func: Callable[[Any], Any], data: Tuple[Tuple[Any, Any], ...]) -> None:
    """Тестирование работы алгоритмов с помощью unittest."""

    def test_func(func: Callable[[Any], Any], key: Any, val: Any) -> Callable[[Any], Any]:
        """Создает кейсы для тестирования."""
        return lambda self: self.assertEqual(func(key), val)

    funcs = {f'test_{i}': test_func(func, key, val) for i, (key, val) in enumerate(data, 1)}
    suite = unittest.TestLoader().loadTestsFromTestCase(type('Tests', (unittest.TestCase,), funcs))

    unittest.TextTestRunner().run(suite)


if __name__ == '__main__':
    test(find_spaceship, (
        (     "X", [0, 0]),
        (  "X\n.", [0, 1]),
        (".X\n..", [1, 1]),
        ("..\n.X", [1, 0]),
        ("..\nX.", [0, 0]),
        (  "X\n.", [0, 1]),
        ("........\nX.......", [0, 0]),
        ("..........\n..........\n.......X..\n..........\n..........", [7, 2]),
        ("..........\n..........\n..........\n........X.\n..........", [8, 1]),
        ("........................", "Spaceship lost forever."),
    ))
