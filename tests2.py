import random
from compressor2 import *


# def run_tests():
#     test_cases = [
#         {"name": "Short test with repeats", "data": [1, 1, 2, 2, 3, 3]},
#         {"name": "50 random numbers with repeats",
#          "data": [random.randint(1, 300) for _ in range(50)]},
#         {"name": "100 random numbers with repeats",
#          "data": [random.randint(1, 300) for _ in range(100)]},
#         {"name": "All single-digit numbers repeated",
#          "data": list(range(1, 10)) * 3},  # каждое число повторяется 3 раза
#         {"name": "Pattern with high repetition",
#          "data": [5] * 20 + [10] * 15 + [15] * 10},
#         {"name": "Mixed case with many duplicates",
#          "data": [1, 1, 1, 2, 2, 3, 4, 4, 4, 4]},
#         {"name": "Single number repeated many times",
#          "data": [42] * 100},
#         {"name": "Empty list", "data": []},
#         {"name": "One element", "data": [7]},
#         # Тест с явным нарушением порядка
#         {"name": "Unsorted order test", "data": [3, 1, 4, 1, 5, 9, 2, 6, 5]},
#         # Критический тест: чередующиеся числа
#         {"name": "Alternating numbers", "data": [1, 2, 1, 2, 1, 2]},
#         # Тест: одинаковые числа не подряд
#         {"name": "Same numbers not consecutive", "data": [1, 2, 1, 3, 1]}
#     ]
#
#     print("Результаты тестирования (списки с повторениями):\n")
#     print(f"{'Тест':<40} {'Исходный размер':<15} {'Сжатый размер':<15} {'Коэффициент сжатия':<18}")
#     print("-" * 100)
#
#     for case in test_cases:
#         original_data = case["data"]
#         serialized = serialize(original_data)
#         deserialized = deserialize(serialized)
#
#         # Проверка корректности
#         if deserialized != original_data:
#             print(f"\nОШИБКА В ТЕСТЕ: {case['name']}")
#             print(f"Исходные данные: {original_data}")
#             print(f"Сериализовано: {serialized}")
#             print(f"Десериализовано: {deserialized}")
#             # Находим разницу
#             print("Первые 20 элементов исходных:", original_data[:20])
#             print("Первые 20 элементов десериализованных:", deserialized[:20])
#             assert False, f"Ошибка в тесте: {case['name']}"
#
#         ratio = calculate_compression_ratio(original_data, serialized)
#         simple_length = len(",".join(map(str, original_data)))
#         compressed_length = len(serialized)
#         print(f"{case['name']:<40} {simple_length:<15} {compressed_length:<15} {ratio:<18}")
#
# if __name__ == "__main__":
#     run_tests()


# import random
# from compressor import *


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
