"""
В этом алгоритме - попытался отдельно обработать тесткейс с однозначными числами.
Идея - мне понравилась, использовал ее в следующей итерации (т.к. все остальные кейсы отрабатываются хуже).
"""

from base128 import *


def serialize(numbers):
    """
    Сериализует список чисел в компактную строку.
    - Все числа 1–9 → строка цифр без разделителей.
    - Есть число ≥10 → base128 через разделитель.
    """
    if not numbers:
        return ""

    separator = '~'

    # Проверяем, все ли числа от 1 до 9
    if all(1 <= num <= 9 for num in numbers):
        # Кодируем как последовательность цифр
        return ''.join(str(num) for num in numbers)
    else:
        # Кодируем каждое число в base128, разделяем запятыми
        parts = [to_base128(num) for num in numbers]
        return separator.join(parts)


def deserialize(s):
    """
    Десериализует строку обратно в список чисел.
    - Нет разделителей и только цифры → посимвольно как 1–9.
    - Есть разделители → разбиваем, декодируем из base128.
    """
    if not s:
        return []

    separator = '~'

    if separator not in s and s.isdigit():
        # Режим: все числа 1–9, строка из цифр
        return [int(char) for char in s]
    else:
        # Режим: base128 через разделитель
        parts = s.split(separator)
        return [from_base128(part) for part in parts]


def calculate_compression_ratio(original, serialized):
    orig_len = len(",".join(map(str, original))) if original else 0
    comp_len = len(serialized)
    return round(orig_len / comp_len, 2) if orig_len > 0 else 0.0
