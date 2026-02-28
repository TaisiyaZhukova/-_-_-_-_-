"""
fib_iterator.py

В этом файле реализованы два варианта итератора
для получения чисел Фибоначчи из списка
"""

from typing import List, Iterator


class FibonacchiLst:
    """
    Классический итератор через __iter__ и __next__

    Он:
    - принимает список чисел
    - возвращает только те элементы,
      которые являются числами Фибоначчи
    """

    def __init__(self, instance: List[int]) -> None:
        """
        Конструктор класса

        instance — входной список чисел
        """

        # Сохраняем переданный список
        self.instance = instance

        # Индекс для перебора списка
        self.idx = 0

        # Если список не пустой —
        # находим максимальное значение
        if instance:
            max_value = max(instance)
        else:
            max_value = 0

        # Генерируем множество чисел Фибоначчи
        # до максимального значения
        self.fib_set = self._generate_fib_set(max_value)

    def _generate_fib_set(self, max_value: int) -> set:
        """
        Генерирует множество чисел Фибоначчи
        до max_value.
        """

        a = 0
        b = 1

        # Используем set для быстрой проверки принадлежности
        fib_numbers = {0, 1}

        # Пока текущее число меньше максимального
        while b <= max_value:

            # Добавляем число в множество
            fib_numbers.add(b)

            # Обновляем значения
            a, b = b, a + b

        return fib_numbers

    def __iter__(self) -> Iterator[int]:
        """
        Метод возвращает сам объект
        Это делает класс итератором
        """
        return self

    def __next__(self) -> int:
        """
        Возвращает следующий элемент
        """

        # Пока индекс меньше длины списка
        while self.idx < len(self.instance):

            # Берём текущий элемент
            current = self.instance[self.idx]

            # Увеличиваем индекс
            self.idx += 1

            # Проверяем: число Фибоначчи?
            if current in self.fib_set:
                return current

        # Если дошли до конца — останавливаем итерацию
        raise StopIteration


# Упрощённый вариант через __getitem__
class FibonacchiLstSimple:
    """
    Итератор через __getitem__
    Python сам будет перебирать индексы
    """

    def __init__(self, instance: List[int]) -> None:

        if instance:
            max_value = max(instance)
        else:
            max_value = 0

        fib_set = self._generate_fib_set(max_value)

        # Сразу создаём отфильтрованный список
        self.data = [
            x for x in instance
            if x in fib_set
        ]

    def _generate_fib_set(self, max_value: int) -> set:

        a = 0
        b = 1
        fib_numbers = {0, 1}

        while b <= max_value:
            fib_numbers.add(b)
            a, b = b, a + b

        return fib_numbers

    def __getitem__(self, index: int) -> int:
        """
        Возвращает элемент по индексу
        """
        return self.data[index]