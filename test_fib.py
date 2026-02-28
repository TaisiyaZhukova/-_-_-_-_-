"""
Тесты для сопрограммы
"""

from gen_fib import my_genn


def test_fib_1():
    gen = my_genn()
    assert gen.send(3) == [0, 1, 1]


def test_fib_2():
    gen = my_genn()
    assert gen.send(5) == [0, 1, 1, 2, 3]


def test_zero():
    gen = my_genn()
    assert gen.send(0) == []


def test_negative():
    gen = my_genn()
    assert gen.send(-3) == []