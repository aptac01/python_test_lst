"""
В этом файле - алгоритм полностью удовлетворяет условиям кроме случаев, когда входные числа - однозначные
"""


def serialize(numbers):
    if not numbers:
        return "0:0:0:"

    n = len(numbers)
    min_val = min(numbers)
    max_val = max(numbers)

    # Определяем диапазон относительно min_val
    range_size = max_val - min_val

    # Вычисляем минимальное число бит для кодирования диапазона
    if range_size == 0:
        bits_per_num = 1  # все числа одинаковые
    else:
        bits_per_num = range_size.bit_length()  # ceil(log2(range_size + 1))

    # Ограничиваем сверху (максимум 9 бит для 1–300)
    bits_per_num = min(bits_per_num, 9)

    # Кодируем каждое число как (число - min_val) в bits_per_num бит
    bit_string = ""
    for num in numbers:
        offset = num - min_val
        bit_string += format(offset, f'0{bits_per_num}b')

    # Дополняем битовую строку до длины, кратной 6 (для Base64)
    padding = (6 - len(bit_string) % 6) % 6
    bit_string += '0' * padding

    # Переводим биты в Base64-подобные символы
    encoded = ""
    for i in range(0, len(bit_string), 6):
        six_bits = bit_string[i:i + 6]
        value = int(six_bits, 2)
        if value < 26:
            encoded += chr(ord('A') + value)
        elif value < 52:
            encoded += chr(ord('a') + value - 26)
        elif value < 62:
            encoded += chr(ord('0') + value - 52)
        elif value == 62:
            encoded += '+'
        else:  # value == 63
            encoded += '/'

    # Заголовок: количество, min_val, bits_per_num, padding
    header = f"{n},{min_val},{bits_per_num},{padding}:"
    return header + encoded


def deserialize(s):
    if s == "0:0:0:":
        return []

    # Разбираем заголовок
    header, data = s.split(':', 1)
    n, min_val, bits_per_num, padding = map(int, header.split(','))

    # Переводим Base64-символы в биты
    bit_string = ""
    for char in data:
        if 'A' <= char <= 'Z':
            value = ord(char) - ord('A')
        elif 'a' <= char <= 'z':
            value = ord(char) - ord('a') + 26
        elif '0' <= char <= '9':
            value = ord(char) - ord('0') + 52
        elif char == '+':
            value = 62
        elif char == '/':
            value = 63
        else:
            raise ValueError(f"Недопустимый символ: {char}")
        bit_string += format(value, '06b')

    # Убираем padding
    if padding:
        bit_string = bit_string[:-padding]

    # Извлекаем числа
    numbers = []
    for i in range(0, len(bit_string), bits_per_num):
        offset_bits = bit_string[i:i + bits_per_num]
        offset = int(offset_bits, 2)
        num = min_val + offset
        numbers.append(num)

    return numbers


def calculate_compression_ratio(original, serialized):
    orig_len = len(",".join(map(str, original))) if original else 0
    comp_len = len(serialized)
    return round(orig_len / comp_len, 2) if orig_len > 0 else 0.0
