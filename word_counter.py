import re
from collections import Counter
import sys

def get_most_frequent_words_with_percentage(filename, top_n=10):
    """
    Считывает файл и возвращает топ N самых частых слов, их количество и процент.
    Возвращает список кортежей: [('слово1', 10, 2.5), ('слово2', 8, 2.0), ...]
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Ошибка: Файл '{filename}' не найден.")
        return [], 0
    except Exception as e:
        print(f"Произошла ошибка при чтении файла: {e}")
        return [], 0

    # Обработка текста: нижний регистр, поиск только буквенных последовательностей
    words = re.findall(r'\b\w+\b', text.lower())
    
    if not words:
        return [], 0

    # Общее количество всех слов в тексте
    total_words = len(words)
    
    # Подсчет частоты
    word_counts = Counter(words)
    
    # Получение ТОП N самых частых слов
    top_items = word_counts.most_common(top_n)
    
    # Добавление процента в результат
    top_items_with_percent = []
    for word, count in top_items:
        percentage = (count / total_words) * 100
        top_items_with_percent.append((word, count, percentage))
    
    return top_items_with_percent, total_words

# Использование скрипта
if __name__ == "__main__":
    # Укажите имя вашего файла здесь
    input_file_name = "input.txt" 
    top_count = 10
    
    results, total_words = get_most_frequent_words_with_percentage(input_file_name, top_count)

    if results:
        print(f"\n--- Топ {top_count} самых частых слов в файле '{input_file_name}' ---")
        print(f"Общее количество слов в тексте: {total_words}\n")
        # Вывод результатов в цикле, используя требуемый шаблон форматирования
        for word, count, percent in results:
            # Форматируем строку: СЛОВО — СКОЛЬКОРАЗВТЕКСТЕ | ПРОЦЕНТСЛОВОТТЕКСТА
            output_string = f"{word} — {count} | {percent:.2f}%"
            print(output_string)
        print("------------------------------------------------------------------\n")
    elif total_words == 0:
        print(f"В файле '{input_file_name}' не найдено слов для анализа или файл пуст.")

