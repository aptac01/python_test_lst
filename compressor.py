"""
В этом файле классный алгоритм, но работает он только с множествами (set в python).
В этом типе данных автоматически убираются дубли, а оставшиеся элементы сортируются по возрастанию.

Судя по требуемым тестам - это неправильно. Нужный тип данных в питоне - list (список)
"""


def serialize(numbers):
    """Сериализует множество чисел с помощью битовой маски"""
    if not numbers:
        return ""

    # Создаём битовую маску для чисел 1–300
    bitmask = 0
    for num in numbers:
        if 1 <= num <= 300:  # Убедимся, что число в допустимом диапазоне
            bitmask |= (1 << (num - 1))  # Сдвигаем бит на позицию num-1

    # Кодируем битовую маску в base64 для компактности
    return encode_bitmask(bitmask)


def deserialize(serialized):
    """Десериализует битовую маску обратно в множество чисел."""
    if not serialized:
        return set()

    bitmask = decode_bitmask(serialized)
    result = set()

    # Восстанавливаем числа из битовой маски
    for i in range(300):
        if bitmask & (1 << i):  # Проверяем, установлен ли i‑й бит
            result.add(i + 1)  # Преобразуем позицию бита в число (1–300)

    return result


# Base64 кодирование для компактного представления битовой маски
BASE64_CHARS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz+/"


def encode_bitmask(bitmask):
    """Кодирует битовую маску в компактную base64 строку."""
    if bitmask == 0:
        return BASE64_CHARS[0]

    encoded = ""
    while bitmask > 0:
        encoded = BASE64_CHARS[bitmask % 64] + encoded
        bitmask = bitmask // 64
    return encoded


def decode_bitmask(s):
    """Декодирует base64 строку в битовую маску."""
    result = 0
    for char in s:
        result = result * 64 + BASE64_CHARS.index(char)
    return result


def calculate_compression_ratio(original_set, serialized_string):
    """Рассчитывает коэффициент сжатия."""
    simple_serialization = ",".join(map(str, sorted(original_set)))
    original_length = len(simple_serialization)
    compressed_length = len(serialized_string)

    if original_length == 0:
        return 0.0

    ratio = original_length / compressed_length
    return round(ratio, 2)
