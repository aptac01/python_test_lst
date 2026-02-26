import random
from compressor3 import *

def run_tests():
    test_cases = [
        # 1. Простейший короткий тест
        {"name": "Short test", "data": [1, 2, 3, 5, 7, 8, 9]},

        # 1. Простейший короткий тест
        {"name": "Short test2", "data": [9,9,9,9,9,9]},

        # 2. Случайные 50 чисел
        {"name": "50 random numbers", "data": list(random.randint(1, 300) for _ in range(50))},

        # 3. Случайные 100 чисел
        {"name": "100 random numbers", "data": list(random.randint(1, 300) for _ in range(100))},

        # 4. Случайные 500 чисел
        {"name": "500 random numbers", "data": list(random.randint(1, 300) for _ in range(500))},

        # 5. Случайные 1000 чисел (с ограничением до 300 уникальных)
        {"name": "1000 random numbers", "data": list(random.randint(1, 300) for _ in range(1000))},

        # 6. Все числа из 1 знака (1–9)
        {"name": "All single-digit numbers", "data": list(range(1, 10))},

        # 7. Все числа из 2 знаков (10–99)
        {"name": "All two-digit numbers", "data": list(range(10, 100))},

        # 8. Все числа из 3 знаков (100–300)
        {"name": "All three-digit numbers", "data": list(range(100, 301))},

        # 9. Каждое число по 3 раза (всего 900 чисел)
        {"name": "Each number 3 times", "data": list([num for num in range(1, 301) for _ in range(3)])}
    ]

    print("Результаты тестирования:\n")
    print(f"{'Тест': <25} {'Исходный размер': <15} {'Сжатый размер': <15} {'Коэффициент сжатия': <18}")
    print("-" * 75)

    for case in test_cases:
        original_data = case["data"]
        serialized = serialize(original_data)
        deserialized = deserialize(serialized)

        # Проверка корректности
        assert deserialized == original_data, f"Ошибка в тесте: {case['name']}, {deserialized} не равно {original_data}"

        ratio = calculate_compression_ratio(original_data, serialized)
        simple_length = len(",".join(map(str, original_data)))
        compressed_length = len(serialized)

        print(f"{case['name']: <25} {simple_length: <15} {compressed_length: <15} {ratio: <18}")


# Запуск тестов
run_tests()
