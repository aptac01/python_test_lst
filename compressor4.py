"""
Финальный вариант архиватора чисел. Скомбинировал подходы из модулей compressor2 и compressor3
"""


def serialize(numbers):
    """
        Сжимает список целых чисел в компактную строку.

        Обрабатывает три сценария:
        1. Пустой список → возвращает фиксированную строку "0:0:0:".
        2. Все числа в диапазоне 1–9 включительно → кодирует как строку цифр.
           Пример: [1, 2, 3] → "23".
        3. Прочие случаи → применяет бинарное кодирование:
           - вычисляет min_val и max_val;
           - определяет bits_per_num (число бит на число, максимум 9);
           - кодирует каждое число как смещение от min_val в bits_per_num бит;
           - дополняет битовую строку нулями до длины, кратной 6;
           - преобразует биты в Base64‑подобные символы (A‑Z, a‑z, 0‑9, +, /);
           - формирует заголовок "{n},{min_val},{bits_per_num},{padding}:";
           - возвращает заголовок + закодированные данные.

        Args:
            numbers (list[int]): список целых чисел для сжатия.

        Returns:
            str: сжатая строка:
                - "0:0:0:" — для пустого списка;
                - "{цифры}" — для чисел 1–9;
                - "{n},{min_val},{bits_per_num},{padding}:{encoded}" — для остальных случаев.
        """
    if not numbers:
        return "0:0:0:"

    # Проверяем, все ли числа малые (от 1 до 9)
    if all(1 <= num <= 9 for num in numbers):
        # Кодируем как последовательность цифр без пробелов
        digit_string = ''.join(str(num) for num in numbers)
        return f"{digit_string}"

    # Текущий алгоритм для больших чисел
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
    """
        Восстанавливает список целых чисел из сжатой строки, созданной serialize().

        Обрабатывает три формата входных данных:
        1. Строка "0:0:0:" → возвращает пустой список [].
        2. Строка полностью состоящая из цифр → декодирует как последовательность цифр:
           разбивает строку на символы и преобразует каждый в int.
           Пример: "123" → [1, 2, 3].
        3. Строка с заголовком и Base64‑кодированием → выполняет десериализацию:
           - разделяет строку на заголовок и закодированные данные по первому ':';
           - из заголовка извлекает n, min_val, bits_per_num, padding;
           - декодирует Base64‑символы в битовую строку (6 бит на символ);
           - убирает padding (последние padding бит);
           - разбивает битовую строку на блоки по bits_per_num бит;
           - каждый блок преобразует в число: num = min_val + offset;
           - собирает и возвращает список чисел.

        Args:
            s (str): сжатая строка, созданная функцией serialize().

        Returns:
            list[int]: восстановленный список целых чисел.

        Raises:
            ValueError: если в закодированной части строки встречается символ,
                не входящий в допустимый набор (A‑Z, a‑z, 0‑9, '+', '/').
        """
    if s == "0:0:0:":
        return []

    # Сначала проверяем, является ли это закодированной последовательностью цифр
    if s.isdigit():
        # Декодируем посимвольно
        numbers = [int(digit) for digit in s]
        return numbers

    # Текущий алгоритм десериализации для больших чисел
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
